# -*- coding: utf-8 -*-
"""把 art.json（含 AI 立绘 base64）、封面主视觉与 engine.js 内联进 template.html，
生成最终单文件 index.html，并提取 UI 脚本做语法检查。"""
import base64
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
template = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()
engine = open(os.path.join(HERE, 'engine.js'), encoding='utf-8').read()
art = json.load(open(os.path.join(HERE, 'art.json'), encoding='utf-8'))

# 内嵌 AI 立绘
ai_dir = os.path.join(HERE, 'portraits_ai')
for cid, sp in art.items():
    p = os.path.join(ai_dir, cid + '.jpg')
    if os.path.exists(p) and os.path.getsize(p) > 20000:
        sp['img'] = 'data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
        sp['imgSize'] = os.path.getsize(p)

cover_img = ''
cover_path = os.path.join(ai_dir, '_cover.jpg')
if os.path.exists(cover_path) and os.path.getsize(cover_path) > 20000:
    cover_img = 'data:image/jpeg;base64,' + base64.b64encode(open(cover_path, 'rb').read()).decode()

if '/*__ENGINE__*/' not in template or '/*__ART__*/' not in template:
    print('模板缺少占位符')
    sys.exit(1)

out = template.replace('/*__ART__*/', 'const ART = ' + json.dumps(art, ensure_ascii=False) + ';')
out = out.replace('/*__ENGINE__*/', engine)
out = out.replace('/*__COVER__*/', 'const COVER_IMG = ' + json.dumps(cover_img) + ';' if cover_img else 'const COVER_IMG = "";')
# 兜底：即使没有封面图也定义变量
if '/*__COVER__*/' in out:
    out = out.replace('/*__COVER__*/', 'const COVER_IMG = "";')

scripts = re.findall(r'<script>(.*?)</script>', out, re.S)
ui_script = scripts[-1] if scripts else ''
check_path = os.path.join(HERE, '.ui_check.js')
open(check_path, 'w', encoding='utf-8').write(ui_script)

node = r'C:\Users\29319\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\node\bin\node.exe'
if os.path.exists(node):
    r = subprocess.run([node, '--check', check_path], capture_output=True, text=True)
    if r.returncode != 0:
        print('UI 脚本语法错误：')
        print(r.stderr)
        sys.exit(1)
    print('UI 脚本语法检查通过')
else:
    print('警告：未找到 node，跳过语法检查')

open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(out)
print('index.html 生成完毕，大小', len(out), '字节，内建立绘', sum(1 for a in art.values() if a.get('img')))

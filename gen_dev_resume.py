# -*- coding: utf-8 -*-
"""生成：游戏开发实习生定向简历 —— 强调润宇实习 + 三个自研游戏项目。"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

OUT = r'C:\Users\29319\Documents\deepseek-harness\default-workspace\portfolio-bondfront\portfolio_docs'
NAVY = RGBColor(0x1F, 0x3A, 0x5F)
GOLD = RGBColor(0xB0, 0x80, 0x1F)
GRAY = RGBColor(0x60, 0x60, 0x60)

doc = Document()
sec = doc.sections[0]
sec.left_margin = sec.right_margin = Cm(1.2)
sec.top_margin = sec.bottom_margin = Cm(0.5)

style = doc.styles['Normal']
style.font.name = '微软雅黑'
style.font.size = Pt(10.5)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')


def set_run(r, size=10.5, bold=False, color=None):
    r.font.size = Pt(size)
    r.font.bold = bold
    if color is not None:
        r.font.color.rgb = color
    r.font.name = '微软雅黑'
    r._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')


def para(text, size=10.5, bold=False, color=None, space_after=2, align=None):
    p = doc.add_paragraph()
    r = p.add_run(text)
    set_run(r, size, bold, color)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.05
    if align is not None:
        p.alignment = align
    return p


def sec_title(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    set_run(r, 13, True, NAVY)
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    pPr = p._p.get_or_add_pPr()
    pBdr = pPr.makeelement(qn('w:pBdr'), {})
    bottom = pPr.makeelement(qn('w:bottom'), {qn('w:val'): 'single', qn('w:sz'): '8', qn('w:space'): '2', qn('w:color'): 'B0801F'})
    pBdr.append(bottom)
    pPr.append(pBdr)
    return p


def entry(title, role, period, bullets):
    p = doc.add_paragraph()
    r = p.add_run(title)
    set_run(r, 11, True, NAVY)
    r2 = p.add_run('　·　' + role + '　' + period)
    set_run(r2, 9.5, False, GRAY)
    p.paragraph_format.space_after = Pt(2)
    for b in bullets:
        p2 = doc.add_paragraph()
        r3 = p2.add_run('· ' + b)
        set_run(r3, 10)
        p2.paragraph_format.space_after = Pt(0)
        p2.paragraph_format.line_spacing = 1.05


# ===== 头部 =====
para('李　民', 20, True, NAVY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para('游戏开发实习生 · 2027 届 · 安徽大学 软件工程 本科', 11, True, GOLD, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para('198-2656-6369 ｜ 微信 2931967883 ｜ 2931967883@qq.com ｜ 可实习 6 个月以上，接受异地', 9.5, color=GRAY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=1)
para('作品集：2931967883-boop.github.io（三个可在线试玩的游戏 + 源码开源）', 9.5, color=GOLD, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=1)

# ===== 实习经历（强调） =====
sec_title('实习经历')
entry('润宇科技有限公司（智拓发展部）· 合肥', '研发工程师 · 实习', '2026.07 – 2026.09', [
    '参与游戏攻略知识库系统开发，独立负责前端查询模块的设计与实现，支持多款热门游戏的攻略关键词检索与展示',
    '对接后端数据接口，与团队协同完成需求分析、接口联调与功能测试；实习约 8 周，产出可运行的前端查询模块并保证项目按期交付',
    '熟悉企业开发流程：Git 协作、前后端联调、需求变更响应与自测交付，具备快速融入团队项目的能力',
])

# ===== 项目经历 =====
sec_title('游戏开发项目（自研 · 全部在线可玩）')
entry('昼耕夜掘 Sow by Day, Mine by Night（像素农场 × 矿洞）', '独立开发', '2026.12', [
    '单文件零依赖 HTML5 游戏（约 3,500 行）：自研 Canvas 游戏引擎——程序化像素渲染、离屏光照合成、瓦片地图 + 脏标记缓存渲染（帧绘制量降 90%）、WebAudio 合成音效与六段 BGM、localStorage 存档',
    '工程化保障：36 项自动化自检 + 25/60 天长时间浸泡测试，开发中修复 10+ 缺陷（存档兼容崩溃 / 碰撞穿透 / 状态残留等）；部署 GitHub Pages',
])
entry('星轨共鸣 Astral Resonance（卡牌战棋自走棋）', '独立开发 · AI 协作', '2026.10 – 2026.12', [
    '纯前端零依赖实现：Canvas 渲染 3×3 布阵战斗，战斗逻辑与页面共用同一份代码，Node 环境可复现全部数值结论',
    '10,000 局蒙特卡洛批量模拟校准平衡性与难度曲线，验证镜像胜率 49.6%（零偏差）',
])
entry('老虎机数值实验室 SLOT LAB（数值工具）', '独立开发', '2026.11', [
    '在线交互式数值工具：赔付表解析校准 + 80 万局 ×2 蒙特卡洛批量验证，实测 RTP 偏差 < ±0.5pp',
])

# ===== 专业技能 =====
sec_title('专业技能')
para('C/C++：面向对象、模板、STL 容器、智能指针与 RAII；数据结构与算法：链表 / 栈 / 队列 / 红黑树 / 哈希，熟悉排序算法与复杂度分析', 10, space_after=1)
para('前端：JavaScript / HTML5 Canvas / CSS，DOM 交互；Python / Node.js 用于数值模拟与自动化脚本', 10, space_after=1)
para('工具链：Git、g++ / CMake、Linux 基本命令；数据库：MySQL（DDL/DML/DQL、索引 B+ 树、事务 ACID）', 10, space_after=1)

# ===== 教育背景 =====
sec_title('教育背景')
para('安徽大学（211 双一流）· 软件工程 本科　2023.09 – 2027.06 ｜ GPA 3.1 ｜ 排名 20%–50% ｜ 主修：C/C++ 程序设计、数据结构、操作系统、数据库系统原理、计算机组成原理', 9.5, space_after=1)

# ===== 游戏经历 =====
sec_title('游戏经历')
para('《三角洲行动》1000h+｜《王者荣耀》1000h+｜《文明 6》500h｜《元气骑士》500h｜《泰拉瑞亚》300h｜《无畏契约》200h', 8.5, space_after=1)

# ===== 自我评价 =====
sec_title('自我评价')
para('团队协作能力强，对开发工作有热情、积极好学；能独立完成模块开发（三个自研游戏可在线试玩为证），也能快速融入企业项目流程', 9.5, space_after=1)

doc.save(os.path.join(OUT, '简历_游戏开发实习生_李民.docx'))
print('游戏开发实习生简历 saved')

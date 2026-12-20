# -*- coding: utf-8 -*-
"""为新增的雷/暗 8 位角色生成 AI 二游风立绘（低频重试，避免限流）。"""
import os
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'portraits_ai')
os.makedirs(OUT, exist_ok=True)

STYLE = (
    "anime character portrait, upper body, centered composition, cel shading, "
    "clean bold lineart, glossy hair highlights, intricate fantasy outfit, "
    "masterpiece, best quality, genshin impact style illustration, "
    "no text, no watermark, no logo, no signature"
)
MISSING = {
    'lg': 'handsome young man, spiky purple hair, golden amber eyes, dark violet lightning armor coat, electric sparks around a spear, confident smirk, dark background with purple glow',
    'lm': 'beautiful young woman, violet twin tails, sharp violet eyes, purple-white light armor dress, chain lightning between her fingertips, energetic smile, dark background with purple glow',
    'lt': 'burly handsome young man, purple hair, helmet with lightning horns, heavy violet plate armor, giant shield crackling with electricity, dark background with purple glow',
    'lu': 'beautiful young woman healer, long lavender hair, gentle smile, white and violet priestess robe, holding a staff with a glowing orb, floating sparks, dark background with purple glow',
    'ds': 'handsome young assassin, slick dark hair with purple sheen, glowing violet eyes, dark fitted leather armor, a curved crimson scythe, dark background with deep purple glow',
    'dw': 'beautiful young woman, dark bob hair with purple highlights, crimson eyes, black and purple combat dress, dual curved daggers, dark background with purple glow',
    'dt': 'handsome young man guardian, dark hair, lower face covered by a mask, heavy obsidian armor with violet runes, massive black shield, dark background with purple glow',
    'da': 'beautiful young woman priestess, long silver-purple hair with a tiara, gentle eyes, black and violet robe, floating dark petals and purple mist, dark background with purple glow',
}
SEEDS = {'lg': 3000, 'lm': 3001, 'lt': 3002, 'lu': 3003, 'ds': 3004, 'dw': 3005, 'dt': 3006, 'da': 3007}


def fetch(url, timeout=240):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read()
    except Exception as e:
        print('   ', type(e).__name__, str(e)[:60])
        return None


for cid in list(MISSING):
    path = os.path.join(OUT, cid + '.jpg')
    if os.path.exists(path) and os.path.getsize(path) > 20000:
        continue
    ok = False
    for attempt in range(6):
        print('generating', cid, 'attempt', attempt + 1)
        q = urllib.parse.quote(MISSING[cid] + ', ' + STYLE)
        url = f'https://image.pollinations.ai/prompt/{q}?width=832&height=1152&nologo=true&seed={SEEDS[cid]}'
        data = fetch(url)
        if data and len(data) > 20000:
            open(path, 'wb').write(data)
            print('  ok', cid, len(data), 'bytes')
            ok = True
            break
        time.sleep(40)
    if not ok:
        print('  GAVE UP', cid)
    time.sleep(20)
print('new portraits done')

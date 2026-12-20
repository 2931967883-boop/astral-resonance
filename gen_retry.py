# -*- coding: utf-8 -*-
"""补生成缺失的立绘：低频重试，避免触发限流。"""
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
    'fy': 'beautiful young woman, orange twin tails with feather ornaments, warm brown eyes, red-orange light armor dress, dual pistols with flame trails, energetic smile, dark background with red glow',
    'cy': 'burly handsome young man, short brown hair, metal helmet with horns, stern gaze, heavy crimson plate armor with molten cracks, massive tower shield, dark background with orange glow',
    'cl': 'handsome young man swordsman, deep blue ponytail, cool cyan eyes, side bangs covering one eye, navy-blue long coat, flowing water blade, dark background with blue glow',
    'xb': 'handsome young man guardian, slick navy hair, lower face covered by a mask, resolute eyes, heavy blue-black armor, hexagonal ice shield, dark background with deep blue glow',
    'jy': 'handsome young assassin, messy green hair, sharp emerald eyes, dark green scarf and light leather armor, twin daggers, wind streaks around him, dark background with green glow',
    'pf': 'handsome rugged man, olive hood over his head, short beard, calm powerful stance, heavy moss-green armor, stone greatshield, dark background with olive green glow',
    '_cover': "epic fantasy game key visual, wide banner, a 3x3 glowing battle grid with golden light lines connecting anime hero silhouettes standing on the tiles, fire blue and green faction glows, dark starry background, golden floating particles, empty space at top center for a title, masterpiece, genshin impact style, no text, no watermark",
}
SEEDS = {'fy': 1001, 'cy': 1002, 'cl': 1004, 'xb': 1007, 'jy': 1009, 'pf': 1010, '_cover': 999}


def fetch(url, timeout=240):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read()
    except Exception as e:
        print('   ', type(e).__name__, str(e)[:60])
        return None


def gen(cid):
    prompt = MISSING[cid] + ', ' + STYLE
    q = urllib.parse.quote(prompt)
    w, h = (1400, 800) if cid == '_cover' else (832, 1152)
    url = f'https://image.pollinations.ai/prompt/{q}?width={w}&height={h}&nologo=true&seed={SEEDS[cid]}'
    return fetch(url)


for cid in list(MISSING):
    path = os.path.join(OUT, cid + '.jpg')
    if os.path.exists(path) and os.path.getsize(path) > 20000:
        continue
    ok = False
    for attempt in range(6):
        print('generating', cid, 'attempt', attempt + 1)
        data = gen(cid)
        if data and len(data) > 20000:
            open(path, 'wb').write(data)
            print('  ok', cid, len(data), 'bytes')
            ok = True
            break
        time.sleep(40)
    if not ok:
        print('  GAVE UP', cid)
    time.sleep(20)
print('retry done')

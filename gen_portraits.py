# -*- coding: utf-8 -*-
"""调用 pollinations.ai（免费、免 key）为 12 位角色生成二游风立绘 + 封面主视觉。
输出 portraits_ai/{id}.jpg，失败自动重试。"""
import json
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

CHARS = [
    ('fj', 'handsome young man, short spiky crimson red hair, sharp amber eyes, black and red armored coat, '
           'flaming curved sword on his back, confident smirk, dark background with red ember glow'),
    ('fy', 'beautiful young woman, orange twin tails with feather ornaments, warm brown eyes, '
           'red-orange light armor dress, dual pistols with flame trails, energetic smile, dark background with red glow'),
    ('cy', 'burly handsome young man, short brown hair, metal helmet with horns, stern gaze, '
           'heavy crimson plate armor with molten cracks, massive tower shield, dark background with orange glow'),
    ('sh', 'beautiful young woman healer, long wavy rose-pink hair, gentle warm smile, '
           'white and crimson priestess robe, holding a lantern staff, floating ember wisps, dark background with warm red glow'),
    ('cl', 'handsome young man swordsman, deep blue ponytail, cool cyan eyes, side bangs covering one eye, '
           'navy-blue long coat, flowing water blade, dark background with blue glow'),
    ('xy', 'beautiful young woman archer, long azure blue hair with a hair clip, sea-blue dress, '
           'holding a bow made of ice, calm serene look, dark background with blue glow'),
    ('xb', 'handsome young man guardian, slick navy hair, lower face covered by a mask, resolute eyes, '
           'heavy blue-black armor, hexagonal ice shield, dark background with deep blue glow'),
    ('cg', 'beautiful young woman priestess, pale blue bob hair with crystal tiara, pearl white robe with blue gradients, '
           'singing pose surrounded by glowing bubbles, dark background with soft blue glow'),
    ('jy', 'handsome young assassin, messy green hair, sharp emerald eyes, dark green scarf and light leather armor, '
           'twin daggers, wind streaks around him, dark background with green glow'),
    ('lr', 'beautiful young woman swordswoman, teal bob hair, one eye covered by a tactical band, '
           'green and white coat, long katana, wind blades swirling, dark background with green glow'),
    ('pf', 'handsome rugged man, olive hood over his head, short beard, calm powerful stance, '
           'heavy moss-green armor, stone greatshield, dark background with olive green glow'),
    ('ql', 'beautiful young woman, long mint-green hair with a flower ornament, gentle eyes, '
           'green and white druid dress, floating petals and gentle wind, dark background with green glow'),
]

COVER_PROMPT = (
    "epic fantasy game key visual, wide banner, a 3x3 glowing battle grid with golden light lines "
    "connecting anime hero silhouettes standing on the tiles, fire blue and green faction glows, "
    "dark starry background, golden floating particles, empty space at top center for a title, "
    "masterpiece, genshin impact style, no text, no watermark"
)


def fetch(url, tries=4, timeout=240):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:
            print('  retry', i + 1, type(e).__name__, str(e)[:80])
            time.sleep(8)
    return None


def gen(prompt, w, h, seed):
    q = urllib.parse.quote(prompt)
    url = f'https://image.pollinations.ai/prompt/{q}?width={w}&height={h}&nologo=true&seed={seed}'
    return fetch(url)


def main():
    jobs = [(cid, f'{desc}, {STYLE}', 832, 1152, 1000 + i) for i, (cid, desc) in enumerate(CHARS)]
    jobs.append(('_cover', COVER_PROMPT, 1400, 800, 999))
    results = {}
    for cid, prompt, w, h, seed in jobs:
        path = os.path.join(OUT, cid + '.jpg')
        if os.path.exists(path) and os.path.getsize(path) > 20000:
            print('skip', cid)
            continue
        print('generating', cid, '...')
        data = gen(prompt, w, h, seed)
        if data and len(data) > 20000:
            open(path, 'wb').write(data)
            print('  ok', cid, len(data), 'bytes')
        else:
            print('  FAILED', cid, len(data) if data else 0)
        time.sleep(3)
    print('done')


if __name__ == '__main__':
    main()

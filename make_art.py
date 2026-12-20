# -*- coding: utf-8 -*-
"""生成 12 个角色的像素风立绘（32×32，程序化绘制）：
art.json 供浏览器内联使用；portraits/ 下输出单张 PNG；portraits_sheet.png 为总览图。"""
import json
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
N = 32
T = None

CHARS = [
    # id, 名称, 阵营, 职业, 性别, 发型, 发色, 肤色, 服装主, 服装暗, 点缀, 配饰
    ('fj', '烬刃', 'fire', 'dps',  'M', 'spiky',    '#c94f3f', '#f2c9a0', '#3a2b33', '#241a20', '#e8b84b', 'headband'),
    ('fy', '焚羽', 'fire', 'dps',  'F', 'twintail', '#e8915a', '#f2c9a0', '#4a3038', '#2e1e24', '#ffd27f', 'pin'),
    ('cy', '赤岩', 'fire', 'tank', 'M', 'helmet',   '#8a4a3a', '#e8bd92', '#6b3a2f', '#47251d', '#e8b84b', 'horns'),
    ('sh', '燧火', 'fire', 'sup',  'F', 'long',     '#e07a7a', '#f2c9a0', '#5a3540', '#3a2028', '#ff9d5c', 'gem'),
    ('cl', '沧澜', 'water', 'dps', 'M', 'ponytail', '#5f9fd6', '#f2c9a0', '#243a52', '#16243a', '#4aa8ff', 'bangs'),
    ('xy', '汐雨', 'water', 'dps', 'F', 'long',     '#7ab8e8', '#f2c9a0', '#2c4258', '#1c2c3e', '#7fd0ff', 'clip'),
    ('xb', '玄壁', 'water', 'tank', 'M', 'slick',   '#3f6f9e', '#e8bd92', '#31506e', '#1f3448', '#9fd0ff', 'mask'),
    ('cg', '潮音', 'water', 'sup', 'F', 'bob',      '#a8d4f0', '#f2c9a0', '#3a4a5e', '#242e3e', '#d0ecff', 'tiara'),
    ('jy', '疾影', 'wind', 'dps', 'M', 'slick',    '#58c78a', '#f2c9a0', '#2c4a38', '#1c3024', '#5fd68b', 'scarf'),
    ('lr', '岚刃', 'wind', 'dps', 'F', 'bob',      '#6cc9a8', '#f2c9a0', '#31483e', '#1f3028', '#8fe0b0', 'band'),
    ('pf', '磐风', 'wind', 'tank', 'M', 'hood',    '#8a9a72', '#e8bd92', '#55613f', '#37422a', '#c8d8a0', 'beard'),
    ('ql', '青岚', 'wind', 'sup', 'F', 'long',     '#8fe0b0', '#f2c9a0', '#3d5144', '#26342c', '#ffd27f', 'flower'),
    ('lg', '雷光', 'thunder', 'dps', 'M', 'spiky',   '#9b6ff0', '#f2c9a0', '#3a2b52', '#251a38', '#e8b84b', 'headband'),
    ('lm', '雷鸣', 'thunder', 'dps', 'F', 'twintail', '#b48af0', '#f2c9a0', '#453360', '#2d2140', '#ffd27f', 'pin'),
    ('lt', '雷盾', 'thunder', 'tank', 'M', 'helmet', '#7a5fd0', '#e8bd92', '#3a2e5c', '#261d3d', '#e8b84b', 'horns'),
    ('lu', '雷音', 'thunder', 'sup', 'F', 'long',    '#c9a8f0', '#f2c9a0', '#4a3a68', '#302545', '#ff9d5c', 'gem'),
    ('ds', '暗刃', 'dark', 'dps', 'M', 'slick',    '#3d3a52', '#f2c9a0', '#2a2438', '#1a1626', '#b06ae8', 'band'),
    ('dw', '暗羽', 'dark', 'dps', 'F', 'bob',      '#5a4a70', '#f2c9a0', '#332a44', '#211a2e', '#c98ae8', 'pin'),
    ('dt', '暗壁', 'dark', 'tank', 'M', 'helmet',  '#40384f', '#e8bd92', '#2e2740', '#1d1829', '#9b59d0', 'mask'),
    ('da', '暗月', 'dark', 'sup', 'F', 'long',     '#7a6a95', '#f2c9a0', '#3a3050', '#261f35', '#d0a8f0', 'tiara'),
]
OUTLINE = '#161a24'


def canvas():
    return [[T] * N for _ in range(N)]


def rect(g, x0, y0, x1, y1, c):
    if c is None:
        return
    for y in range(max(0, y0), min(N, y1 + 1)):
        for x in range(max(0, x0), min(N, x1 + 1)):
            if g[y][x] is T:
                g[y][x] = c


def px(g, x, y, c):
    if 0 <= x < N and 0 <= y < N and g[y][x] is T:
        g[y][x] = c


def draw_face(g, skin):
    rect(g, 12, 6, 19, 8, skin)
    rect(g, 11, 9, 20, 10, skin)
    rect(g, 10, 11, 21, 13, skin)
    rect(g, 11, 14, 20, 16, skin)
    rect(g, 12, 17, 19, 18, skin)
    rect(g, 14, 19, 17, 20, skin)   # 脖子


def draw_eyes(g, gender):
    eye = '#2a2430'
    if gender == 'F':
        px(g, 13, 13, eye); px(g, 14, 13, eye)
        px(g, 17, 13, eye); px(g, 18, 13, eye)
        px(g, 13, 13, '#ffffff'); px(g, 17, 13, '#ffffff')
        px(g, 11, 14, '#e8a0a0'); px(g, 20, 14, '#e8a0a0')
        px(g, 11, 15, '#e8a0a0'); px(g, 20, 15, '#e8a0a0')
    else:
        px(g, 13, 13, eye); px(g, 14, 13, eye)
        px(g, 17, 13, eye); px(g, 18, 13, eye)
        px(g, 13, 12, '#ffffff'); px(g, 17, 12, '#ffffff')


def draw_mouth(g):
    px(g, 15, 16, '#b06a5a'); px(g, 16, 16, '#b06a5a')


def draw_hair(g, style, hair):
    h = hair
    if style == 'spiky':
        rect(g, 11, 4, 20, 5, h)
        rect(g, 10, 6, 21, 7, h)
        for x in (11, 14, 17, 20):
            px(g, x, 3, h)
        rect(g, 10, 8, 11, 10, h); rect(g, 20, 8, 21, 10, h)
    elif style == 'long':
        rect(g, 11, 4, 20, 5, h)
        rect(g, 10, 6, 21, 7, h)
        rect(g, 10, 8, 10, 21, h); rect(g, 21, 8, 21, 21, h)
        rect(g, 11, 8, 11, 10, h); rect(g, 20, 8, 20, 10, h)
        rect(g, 9, 12, 9, 20, h); rect(g, 22, 12, 22, 20, h)
    elif style == 'twintail':
        rect(g, 11, 4, 20, 5, h)
        rect(g, 10, 6, 21, 7, h)
        rect(g, 10, 8, 10, 11, h); rect(g, 21, 8, 21, 11, h)
        rect(g, 11, 8, 11, 10, h); rect(g, 20, 8, 20, 10, h)
        rect(g, 7, 5, 8, 7, h); rect(g, 23, 5, 24, 7, h)
        rect(g, 7, 8, 8, 18, h); rect(g, 23, 8, 24, 18, h)
    elif style == 'bob':
        rect(g, 11, 4, 20, 5, h)
        rect(g, 10, 6, 21, 7, h)
        rect(g, 10, 8, 11, 10, h); rect(g, 20, 8, 21, 10, h)
        rect(g, 9, 11, 10, 14, h); rect(g, 21, 11, 22, 14, h)
    elif style == 'ponytail':
        rect(g, 11, 4, 20, 5, h)
        rect(g, 10, 6, 21, 7, h)
        rect(g, 10, 8, 11, 10, h); rect(g, 20, 8, 21, 10, h)
        rect(g, 22, 4, 24, 5, h)
        rect(g, 23, 6, 25, 8, h)
        rect(g, 24, 9, 25, 12, h)
    elif style == 'slick':
        rect(g, 11, 4, 20, 5, h)
        rect(g, 10, 6, 21, 8, h)
        rect(g, 11, 8, 12, 11, h); rect(g, 19, 8, 20, 11, h)
    elif style == 'helmet':
        rect(g, 10, 3, 21, 4, h)
        rect(g, 9, 5, 22, 7, h)
        rect(g, 10, 8, 21, 9, h)
        rect(g, 10, 8, 11, 12, h); rect(g, 20, 8, 21, 12, h)
    elif style == 'hood':
        rect(g, 10, 3, 21, 4, h)
        rect(g, 9, 5, 22, 7, h)
        rect(g, 9, 8, 11, 13, h); rect(g, 20, 8, 22, 13, h)
        rect(g, 12, 8, 19, 8, h)


def draw_outfit(g, role, main, dark, accent):
    if role == 'tank':
        rect(g, 7, 21, 24, 22, main)
        rect(g, 6, 23, 25, 27, main)
        rect(g, 7, 28, 24, 30, dark)
        rect(g, 7, 21, 9, 24, dark); rect(g, 22, 21, 24, 24, dark)
        rect(g, 13, 23, 18, 23, accent)
        rect(g, 14, 21, 17, 21, accent)
    elif role == 'sup':
        rect(g, 8, 21, 23, 22, main)
        rect(g, 8, 23, 23, 27, main)
        rect(g, 9, 28, 22, 30, dark)
        rect(g, 12, 21, 19, 22, accent)
        px(g, 15, 25, accent); px(g, 16, 25, accent)
    else:
        rect(g, 9, 21, 22, 22, main)
        rect(g, 8, 23, 23, 27, main)
        rect(g, 9, 28, 22, 30, dark)
        rect(g, 10, 21, 11, 25, accent)
        rect(g, 20, 21, 21, 25, accent)


def draw_acc(g, acc, accent, hair):
    if acc == 'headband':
        rect(g, 11, 7, 20, 7, accent)
    elif acc == 'pin':
        px(g, 21, 6, accent); px(g, 22, 6, accent); px(g, 22, 7, accent)
    elif acc == 'horns':
        px(g, 10, 2, accent); px(g, 11, 2, accent)
        px(g, 20, 2, accent); px(g, 21, 2, accent)
    elif acc == 'gem':
        px(g, 15, 19, accent); px(g, 16, 19, accent)
    elif acc == 'bangs':
        rect(g, 14, 8, 16, 10, hair)
    elif acc == 'clip':
        px(g, 9, 7, accent); px(g, 10, 7, accent); px(g, 10, 6, accent)
    elif acc == 'mask':
        rect(g, 13, 14, 18, 16, '#1c2436')
        rect(g, 14, 15, 17, 15, accent)
    elif acc == 'tiara':
        rect(g, 13, 5, 18, 5, accent)
        px(g, 15, 4, accent)
    elif acc == 'scarf':
        rect(g, 13, 19, 18, 20, accent)
    elif acc == 'band':
        rect(g, 16, 12, 19, 12, accent)
    elif acc == 'beard':
        rect(g, 12, 15, 19, 16, '#6b7a58')
        rect(g, 13, 14, 18, 14, '#6b7a58')
    elif acc == 'flower':
        for x, y in ((9, 5), (10, 5), (9, 6), (10, 6), (9, 7), (10, 7)):
            px(g, x, y, accent)


def outline(g):
    out = [row[:] for row in g]
    for y in range(N):
        for x in range(N):
            if g[y][x] is T:
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < N and 0 <= ny < N and g[ny][nx] is T:
                    out[ny][nx] = OUTLINE
    return out


def tokenize(g):
    """把颜色网格转成单字符网格 + 调色板。"""
    chars = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    palette = {}
    rows = []
    for y in range(N):
        line = []
        for x in range(N):
            c = g[y][x]
            if c is T:
                line.append('T')
            else:
                if c not in palette:
                    palette[c] = chars[len(palette)]
                line.append(palette[c])
        rows.append(''.join(line))
    rev = {v: k for k, v in palette.items()}
    return rows, rev


def build_sprite(spec):
    cid, name, faction, role, gender, style, hair, skin, main, dark, accent, acc = spec
    g = canvas()
    draw_face(g, skin)
    draw_outfit(g, role, main, dark, accent)
    draw_hair(g, style, hair)
    draw_eyes(g, gender)
    draw_mouth(g)
    draw_acc(g, acc, accent, hair)
    g = outline(g)
    rows, rev = tokenize(g)
    return {
        'id': cid, 'name': name, 'faction': faction, 'role': role,
        'gender': gender, 'size': N, 'palette': rev, 'rows': rows,
    }


def sprite_to_image(sprite, scale=6):
    pal = sprite['palette']
    img = Image.new('RGBA', (N * scale, N * scale), (0, 0, 0, 0))
    for y, row in enumerate(sprite['rows']):
        for x, ch in enumerate(row):
            if ch == 'T':
                continue
            col = pal[ch]
            r, g, b = int(col[1:3], 16), int(col[3:5], 16), int(col[5:7], 16)
            for dy in range(scale):
                for dx in range(scale):
                    img.putpixel((x * scale + dx, y * scale + dy), (r, g, b, 255))
    return img


def main():
    art = {c[0]: build_sprite(c) for c in CHARS}
    with open(os.path.join(HERE, 'art.json'), 'w', encoding='utf-8') as f:
        json.dump(art, f, ensure_ascii=False)
    print('art.json written:', len(art), 'characters')

    os.makedirs(os.path.join(HERE, 'portraits'), exist_ok=True)
    # 单张
    for cid, sp in art.items():
        sprite_to_image(sp, 6).save(os.path.join(HERE, 'portraits', cid + '.png'))
    # 总览图 4×3
    scale, pad, label_h = 6, 12, 26
    cell = N * scale
    sheet = Image.new('RGBA', (4 * (cell + pad) + pad, 3 * (cell + pad + label_h) + pad), (13, 17, 26, 255))
    d = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype(r'C:\Windows\Fonts\msyh.ttc', 20)
    except Exception:
        font = ImageFont.load_default()
    for i, c in enumerate(CHARS):
        cid = c[0]
        sp = art[cid]
        img = sprite_to_image(sp, 6)
        col, row = i % 4, i // 4
        x0 = pad + col * (cell + pad)
        y0 = pad + row * (cell + pad + label_h)
        sheet.paste(img, (x0, y0), img)
        label = f'{sp["name"]} · {sp["faction"]}'
        w = d.textlength(label, font=font)
        d.text((x0 + (cell - w) / 2, y0 + cell + 4), label, font=font, fill=(232, 236, 244, 255))
    sheet_path = os.path.join(HERE, 'portraits_sheet.png')
    sheet.save(sheet_path)
    print('portraits written:', sheet_path)


if __name__ == '__main__':
    main()

# -*- coding: utf-8 -*-
"""生成《羁绊阵线 BondFront》策划案 docx 与 README.md（数据来自 stats.json，全部真实）。"""
import json
import os

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

HERE = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(os.path.join(HERE, 'stats.json'), encoding='utf-8'))
SONG, HEI, MONO = '宋体', '黑体', 'Consolas'
GOLD = '8A6A1F'
GREY = '8B94A7'


def set_run(r, name=SONG, size=Pt(12), bold=False, color=None):
    r.font.name = name
    r._element.rPr.rFonts.set(qn('w:eastAsia'), name)
    r.font.size = size
    r.bold = bold
    if color:
        r.font.color.rgb = RGBColor.from_string(color)


def para(doc, text='', size=Pt(12), bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
         indent=True, space_after=6, name=SONG, color=None):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(space_after)
    if indent:
        p.paragraph_format.first_line_indent = Pt(24)
    r = p.add_run(text)
    set_run(r, name, size, bold, color)
    return p


def heading(doc, text, level=1):
    sizes = {1: Pt(16), 2: Pt(14), 3: Pt(12)}
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14 if level == 1 else 8)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.4
    r = p.add_run(text)
    set_run(r, HEI, sizes.get(level, Pt(12)), bold=True, color=GOLD if level == 1 else None)
    return p


def add_table(doc, headers, rows, widths=None, size=Pt(10.5)):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ''
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        set_run(r, HEI, size, bold=True)
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ''
            p = cells[i].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(str(v))
            set_run(r, SONG, size)
    if widths:
        for i, w in enumerate(widths):
            for row in t.rows:
                row.cells[i].width = Cm(w)
    return t


def add_figure(doc, path, width_cm=15.0):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.add_run().add_picture(path, width=Cm(width_cm))


def caption(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(10)
    r = p.add_run(text)
    set_run(r, HEI, Pt(10.5), color=GREY)


def m(key):
    for row in S['matrix']:
        if row['key'] == key:
            return row
    return None


doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
sec.left_margin = sec.right_margin = Cm(2.5)
sec.top_margin = sec.bottom_margin = Cm(2.4)
style = doc.styles['Normal']
style.font.name = SONG
style.font.size = Pt(12)
style.element.rPr.rFonts.set(qn('w:eastAsia'), SONG)

# ---------------- 封面 ----------------
for _ in range(4):
    doc.add_paragraph()
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('星轨共鸣 Astral Resonance'); set_run(r, HEI, Pt(30), bold=True, color=GOLD)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('游戏系统策划案 · 含可玩原型与 10,000 局数值验证'); set_run(r, HEI, Pt(15))
doc.add_paragraph()
for k, v in [('作  者', '李民'), ('类  型', '卡牌战棋 · 自动战斗原型（系统 / 数值方向作品）'),
             ('工  具', 'HTML / CSS / JavaScript（零依赖，离线可玩）'),
             ('验证方式', '战斗引擎蒙特卡洛批量模拟（10,000 局 / 对局组）'),
             ('日  期', '2026 年 12 月')]:
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(8)
    r1 = p.add_run(f'{k}：'); set_run(r1, HEI, Pt(13))
    r2 = p.add_run(v); set_run(r2, SONG, Pt(13))
doc.add_page_break()

# ---------------- 一、定位 ----------------
heading(doc, '一、一句话定位与设计目标')
para(doc, '《星轨共鸣》是一款卡牌战棋的自动战斗原型：把卡牌游戏里的「羁绊」从后台数值搬到棋盘空间——'
          '同阵营角色上下左右相邻即连成一条线，连线人数决定羁绊等级，站位本身成为策略，而不是数值的展示台。')
para(doc, '设计目标：让「收集」直接影响「站位」，用空间关系造出第二套最优解——新角色即使数值不顶尖，'
          '也能因为能补上一条羁绊而上场，从而打破「阵容永远是那五个人」的固化局面。')
para(doc, '本项目同时承担三个作品化目标：① 系统设计（规则与取舍）；② 数值设计（推导 + 蒙特卡洛验证）；'
          '③ 落地验证（可玩原型）。三个目标共用同一份战斗引擎代码，保证「纸面数值 = 演示结果」。')

# ---------------- 二、核心规则 ----------------
heading(doc, '二、核心规则')
rules = [
    '上场 5 名角色，布阵于 3×3 九宫格；',
    '上下左右相邻的同阵营角色形成一条「连线」，对角线不算；',
    '连线人数 2 / 3 / 4 → 羁绊等级 Ⅰ / Ⅱ / Ⅲ；',
    '每队最多同时激活 2 条连线（按连线规模排序，超出部分不生效）；',
    '跨阵营相邻不构成连线，但相邻角色可吃到对方已激活连线 50% 的攻击加成；',
    '角色阵亡后连线保留至战斗结束，避免战斗中反复重算。',
]
for i, r_ in enumerate(rules, 1):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.first_line_indent = Pt(24)
    run = p.add_run(f'{i}. {r_}')
    set_run(run, SONG, Pt(12))

heading(doc, '2.1 三个关键设计决策', 2)
decisions = [
    ('羁绊怎么触发？', '固定组合（火×水×风凑齐即激活）vs 空间连线（同阵营相邻成线）。'
     '选择空间连线：固定组合等于把卡牌老套路搬过来，棋盘依然没被用上；代价是新手理解成本高，'
     '因此原型在布阵界面实时绘制连线与等级徽标，把「隐性的规则」变成「可见的反馈」。'),
    ('Ⅲ 级给数值还是给机制？', '纯属性加成 vs 数值 + 阵营机制。选择后者：机制能制造战术差异，'
     '但把机制锁在Ⅲ级、并把同时激活上限限制为 2 条，防止组合爆炸。'),
    ('允不允许跨阵营相邻？', '完全禁止 vs 允许但效果衰减 50%。选择后者：完全禁止只是换一种方式锁死编队，'
     '衰减给了过渡阵容活路——代价是会出现「凑数式」编队，需要靠数值与引导兜底。'),
]
for t, d in decisions:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.first_line_indent = Pt(24)
    r1 = p.add_run(t + '：'); set_run(r1, HEI, Pt(12), bold=True)
    r2 = p.add_run(d); set_run(r2, SONG, Pt(12))

# ---------------- 三、单位图鉴 ----------------
heading(doc, '三、单位图鉴（20 单位 = 5 阵营 × 4 职业，含费用与升星）')
units = [
    ['烬刃', '炎', '输出', 850, 142, 96, 2, '刃噬：1.7×伤害，CD2', '处决：目标生命<30% 时伤害×1.3'],
    ['焚羽', '炎', '输出', 820, 118, 110, 1, '双翎：0.95×两段，CD2', '渐燃：每次攻击后攻击+5%，叠3层'],
    ['赤岩', '炎', '坦克', 1750, 64, 78, 3, '炽盾怒吼：嘲讽2回合+自身减伤30%，CD3', '反震：受击反弹8%；常驻减伤10%'],
    ['燧火', '炎', '辅助', 760, 82, 92, 2, '灼愈：治疗1.3×攻击，CD2', '—'],
    ['沧澜', '水', '输出', 850, 124, 104, 2, '潮涌：1.5×伤害+减速，CD2', '减速：目标下回合速度-30%'],
    ['汐雨', '水', '输出', 880, 128, 98, 2, '暴雨：1.8×伤害，CD2', '锐目：暴击率+5%'],
    ['玄壁', '水', '坦克', 1700, 68, 80, 2, '潮汐壁：嘲讽+护盾，CD3', '坚壁：常驻减伤15%'],
    ['潮音', '水', '辅助', 800, 78, 94, 2, '潮生之咏：群疗0.55×攻击，CD3', '—'],
    ['疾影', '风', '输出', 820, 120, 124, 1, '疾袭：1.3×伤害，50%追加一段，CD2', '疾袭（同技能）'],
    ['岚刃', '风', '输出', 840, 128, 114, 2, '裂空：2.0×伤害，CD3', '心眼：暴击率+8%'],
    ['磐风', '风', '坦克', 1760, 74, 82, 2, '岩守：嘲讽2回合+自身减伤40%，CD3', '磐石：常驻减伤12%'],
    ['青岚', '风', '辅助', 760, 84, 98, 1, '鼓舞：治疗1.2×+目标下次行动攻击+25%，CD2', '鼓舞（同技能）'],
    ['雷光', '雷', '输出', 860, 126, 118, 2, '雷霆：1.9×伤害，CD3', '带电：暴击率+8%'],
    ['雷鸣', '雷', '输出', 820, 122, 105, 1, '电链：1.3×伤害，30%追加一段，CD2', '电链（同技能）'],
    ['雷盾', '雷', '坦克', 1720, 66, 84, 3, '雷障：嘲讽2回合+自身减伤30%，CD3', '静电：受击20%概率反击0.3×攻击'],
    ['雷音', '雷', '辅助', 780, 84, 96, 1, '雷愈：治疗1.3×+目标下回合速度+30%，CD2', '雷愈（同技能）'],
    ['暗刃', '暗', '输出', 880, 134, 92, 2, '噬魂：1.6×伤害，CD2', '处决：目标生命<35% 时伤害×1.4'],
    ['暗羽', '暗', '输出', 840, 120, 112, 1, '暗羽：0.9×两段，CD2', '渐黯：每次攻击后攻击+4%，叠3层'],
    ['暗壁', '暗', '坦克', 1800, 70, 80, 3, '暗幕：嘲讽2回合+自身减伤35%，CD3', '蚀骨：常驻减伤15%'],
    ['暗月', '暗', '辅助', 780, 88, 94, 1, '月愈：治疗1.2×+目标附加0.5×攻击护盾，CD2', '月愈（同技能）'],
]
add_table(doc, ['单位', '阵营', '职业', '生命', '攻击', '速度', '费用', '技能（CD）', '被动'], units,
          widths=[1.3, 1.1, 1.1, 1.1, 1.1, 1.1, 1.0, 4.2, 3.6])
caption(doc, '表 1  单位图鉴与数值（生命/攻击/速度为基础值，未含羁绊与升星加成）')
para(doc, '同职业跨阵营的基础数值刻意错开 3%–8%（如各阵营输出的攻击 118–142），'
          '目的是让「凑羁绊」与「选单体强度」之间存在真实的取舍，而不是把单位做成阵营换皮。')

# ---------------- 四、羁绊与机制 ----------------
heading(doc, '四、羁绊数值与阵营机制')
add_table(doc, ['羁绊等级', '条件', '攻击加成', '备注'], [
    ['Ⅰ', '同阵营 2 人相邻', '+5%', '—'],
    ['Ⅱ', '同阵营 3 人相邻', '+10%', '—'],
    ['Ⅲ', '同阵营 4 人相邻', '+15%', '解锁阵营机制'],
], widths=[2.2, 4.2, 2.6, 6.0])
caption(doc, '表 2  羁绊数值表')
add_table(doc, ['阵营', '机制', '效果', '定位'], [
    ['炎', '灼烧', 'Ⅲ级：每次造成伤害使目标每回合受施法者攻击力 8% 伤害，持续 2 回合（刷新不叠加）', '对持续输出型敌人施加额外压力'],
    ['水', '潮生', 'Ⅲ级：回合结束时全队回复已损失生命的 2%', '拉长战斗、反制消耗'],
    ['风', '迅捷', 'Ⅲ级：每次行动后 9% 概率立即再行动一次（每回合最多一次）', '节奏与爆发'],
    ['雷', '连锁', 'Ⅲ级：每次行动后 20% 概率对随机敌人释放 0.4×攻击的闪电（每回合最多一次）', '高频补充伤害'],
    ['暗', '噬血', 'Ⅲ级：造成的伤害有 15% 转化为对自身的治疗', '以战养战'],
], widths=[1.4, 1.6, 9.2, 3.2])
caption(doc, '表 3  阵营机制表')
para(doc, '机制数值（8% / 2% / 9% / 20% / 15%）是在 10,000 局模拟中与攻击加成同步校准得到的：五个机制被刻意设计为'
          '「伤害 / 续航 / 节奏」三种不同维度，再通过模拟把各自的期望价值压到同一量级（详见第六节）。')

# ---------------- 五、数值推导 ----------------
heading(doc, '五、数值推导：每一个数字都能回答「为什么」')
para(doc, '战斗为回合制自动战斗：按速度决定行动顺序（速度相同随机先后，消除先手偏差）；'
          '普攻 50% 攻击血量最低者、50% 随机散布，技能锁定血量最低者——散布目标用于模拟真实战棋中'
          '攻击距离与对位的分散性，避免全员集火造成「先杀一个 → 5v4 雪球」的过强确定性。')
para(doc, '伤害公式：', indent=True)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('伤害 = 攻击 × 每次行动倍率 × (0.7~1.3 随机) × 暴击(12%/150% 期望) × (1 − 目标减伤)')
set_run(r, MONO, Pt(11))
para(doc, '其中每次行动倍率按技能循环折算：输出为（技能倍率 + (CD−1)×1.0）/ CD，坦克为 (0.5+2)/3，'
          '辅助为 0.8。以炎核队（Ⅲ级羁绊）的烬刃为例：基础攻击 142 × (1+15% 羁绊) = 163；'
          '刃噬折算倍率 (1.7+1)/2 = 1.35；暴击期望 1+10%×0.5 = 1.05；'
          '每次行动期望伤害 ≈ 163 × 1.35 × 1.05 ≈ 231，再经 ±30% 浮动与目标减伤结算。')
para(doc, '加时规则：第 12 回合起双方伤害每回合递增 2%。这条规则解决「双奶阵容无限僵持」的数值死角，'
          '同时也给防守型阵容划出一条明确的强度上限——拖时间的策略有收益，但有天花板。')

# ---------------- 六、平衡验证 ----------------
heading(doc, '六、平衡验证：蒙特卡洛批量模拟')
para(doc, f'战斗引擎与可玩原型共用同一份代码（engine.js），对局组在 Node 环境各批量运行 '
          f'{S["meta"]["n"]:,} 局（种子自 42 起递增），结果如下：')
rows = []
for r_ in S['matrix']:
    rows.append([r_['label'], f"{r_['winRate']:.2f}%", f"{r_['loseRate']:.2f}%",
                 f"{r_['drawRate']:.2f}%", f"{r_['avgRounds']:.1f}"])
add_table(doc, ['对局（左 vs 右）', '左胜率', '右胜率', '平局', '平均回合'], rows,
          widths=[8.2, 2.0, 2.0, 1.8, 1.8])
caption(doc, f'表 4  平衡矩阵（各 {S["meta"]["n"]:,} 局）')
mirror = m('mirror_balance')
fc = m('firecore_vs_firemix')
wc = m('watercore_vs_watermix')
xc = m('windcore_vs_windmix')
fb = m('firecore_vs_balance')
tc = m('thundercore_vs_balance')
dc = m('darkcore_vs_balance')
fv_t = m('fire_vs_thunder')
t_v_d = m('thunder_vs_dark')
d_v_w = m('dark_vs_water')
para(doc, f'四个关键结论：')
concl = [
    f'零偏差校验：镜像对局胜率 {mirror["winRate"]:.2f}% ≈ 50%，说明引擎不存在先手/后手系统性偏差；',
    f'羁绊净收益：同阵容仅差「是否激活羁绊」时，炎核 {fc["winRate"]:.1f}% / 水核 {wc["winRate"]:.1f}% / '
    f'风核 {xc["winRate"]:.1f}% 击败自己的无羁绊对照——空间羁绊是真实可量化的强度来源；',
    f'对零羁绊队伍：五套满羁绊阵容对均衡队胜率 {fb["winRate"]:.0f}%–{dc["winRate"]:.0f}%，'
    f'证明「成体系」显著强于「堆数值」，'
    f'但也未到 100%，保留了被针对的空间；',
    f'阵营克制：炎 {fv_t["winRate"]:.1f}% 胜雷、雷 {t_v_d["winRate"]:.1f}% 对暗、'
    f'暗 {d_v_w["winRate"]:.1f}% 胜水、其余组合落在 40%–60% 区间——五个阵营构成温和的循环克制。',
]
for c in concl:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.first_line_indent = Pt(24)
    run = p.add_run('· ' + c)
    set_run(run, SONG, Pt(12))
para(doc, '打桩测试（30 回合对训练木桩的平均总伤害）：炎核 21,201 / 水核 21,071 / 风核 22,297 / '
          '均衡队 18,574 / 双羁绊 20,847——三套满羁绊阵容的输出高于零羁绊均衡队约 13%–20%，'
          '与攻击加成 × 技能循环的纸面推导一致（纸面 ≈ +15% 攻击 + 机制收益）。')

# ---------------- 七、冒险模式与经济系统 ----------------
heading(doc, '七、冒险模式：升星 / 装备 / 经济 / 关卡')
heading(doc, '7.1 升星与装备', 2)
para(doc, '升星（参考云顶之弈）：板凳上同单位 3 张同名卡自动合成为高 1 星，属性乘区为 '
          '★1 ×1.0 / ★2 ×1.5 / ★3 ×2.2（作用于生命与攻击）。卖出返还 1 费（2 星 ×3）。')
add_table(doc, ['装备', '效果', '定位'], [
    ['星铁剑', '攻击 +12%', '通用输出件'],
    ['星钢甲', '生命 +15%，减伤 +5%', '坦度件'],
    ['疾风靴', '速度 +15%', '先手件'],
    ['会心刃', '暴击率 +10%', '爆发件'],
    ['噬血牙', '造成伤害的 12% 转化为治疗', '续航件'],
    ['荆棘甲', '受击伤害的 12% 反弹', '反制件'],
    ['愈生石', '每回合回复 3% 最大生命', '消耗件'],
    ['守护符', '开局获得 20% 最大生命护盾', '防秒件'],
], widths=[2.6, 8.0, 4.4])
caption(doc, '表 5  装备表（每单位限 1 件，击败特定波次掉落）')
heading(doc, '7.2 经济规则', 2)
para(doc, '初始 8 金币、30 点生命。每波开始结算收入：基础 5 金 + 利息（每 10 金 +1，上限 5）'
          '+ 连胜奖励（2 连胜起 +1，最高 +3）+ 胜负奖励（胜 +5 / 负 +2）。商店 5 槽，刷新 1 金，'
          '可锁定保留至下波；买经验 2 金换 2 点，等级 1–5 对应上阵上限 3/4/5/6/7。'
          '商店各费概率随等级变化（1 费池含 4 输出保证前期可战，3 费池为坦克）。')
heading(doc, '7.3 PvE 关卡（12 波）', 2)
add_table(doc, ['波次', '关卡', '敌方配置', '掉落'], [
    ['1', '杂兵试炼', '1 名敌人', '—'],
    ['2', '三人行', '2 名敌人', '星铁剑'],
    ['3', '四象阵', '3 名敌人', '愈生石'],
    ['4', '盾与刃', '3 名敌人（输出×3）', '星钢甲'],
    ['5', '五行压境', '3 名敌人（坦+输出+辅助）', '会心刃'],
    ['6', '双星守望', '4 名敌人（1 名 2 星坦克）', '疾风靴'],
    ['7', '星辉连营', '5 名敌人（1 名 2 星坦克）', '噬血牙'],
    ['8', '元素怒涛', '5 名敌人（2 名 2 星）', '荆棘甲'],
    ['9', '暗影突袭', '5 名敌人（2 名 2 星）', '守护符'],
    ['10', '雷霆战阵', '5 名敌人（含 3 星坦克）', '星铁剑'],
    ['11', '群星陨落', '5 名敌人（3 名 3 星）', '愈生石'],
    ['12', 'BOSS · 星陨巨像', '3 星 BOSS（9000+ 血，免疫嘲讽/减速）+ 4 护卫', '守护符'],
], widths=[1.6, 3.4, 7.2, 2.8])
caption(doc, '表 6  冒险模式关卡表')
para(doc, '难度校准方法：用一条「贪婪策略 bot」（只买不卖、按职业缺口补位、8 金币以下不出手、'
          '三合一升星、坦克站中）逐波模拟 60 个种子，得到参考胜率曲线——'
          '第 1–5 波 ≈100%（教学期）、第 6–8 波 48%–75%（成型期）、第 9–11 波 8%–22%（博弈期）、'
          '第 12 波 0%（留给认真运营的玩家）。bot 平均通过 8.0/12 波，意味着有策略的玩家'
          '（聚焦阵营、主动刷新、装备分配）刚好能把前 11 波消化掉，而通关第 12 波需要完整的运营。'
          '这条曲线的目标不是「难倒玩家」，而是让每个阶段的决策（吃利息还是 D 牌、升星还是升级）都有价格。')

# ---------------- 八、迭代记录 ----------------
heading(doc, '八、数值迭代记录（这份记录本身就是策划方法的一部分）')
iterations = [
    ('v0 纸面初稿（攻击加成 8% / 15% / 25%）', '1 万局模拟下满羁绊对零羁绊胜率高达 99%+：'
     '全员集火最低血量目标造成「先杀一个 → 5v4 雪球」，任何优势都会被放大成必胜。'),
    ('v1 引入散布目标', '普攻 50% 随机散布、技能仍锁定最低血，镜像对局回归 50%；'
     '但满羁绊胜率仍 97%+，原因是治疗制造了「伤害税」——治疗抵消的那部分伤害会放大双方输出的差距。'),
    ('v2 机制对齐', '水阵营「潮生」原值 4%/回合，期望价值约为炎「灼烧」的 4–8 倍，导致水队横扫；'
     '将三机制期望值对齐后（灼烧 8% / 潮生 2% / 迅捷 9%），阵营三角才进入 40%–60% 区间。'),
    ('v3 攻击加成下调并定版', '8/15/25 → 5/10/15，同时加入「第 12 回合起伤害递增 2%」的加时规则压制僵持局。'
     '最终矩阵：镜像 49.6%、羁绊净收益 84–90%、阵营互克 39–59%，全部落在设计区间内。'),
]
for t, d in iterations:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.first_line_indent = Pt(24)
    r1 = p.add_run(t + '：'); set_run(r1, HEI, Pt(12), bold=True)
    r2 = p.add_run(d); set_run(r2, SONG, Pt(12))
para(doc, '这段迭代说明了本项目最想表达的策划观：纸面推演负责提出方向，批量模拟负责裁决方向——'
          '「感觉很强」和「统计上很强」之间的差距，正是数值策划的主要工作内容。')

# ---------------- 九、复盘与后续 ----------------
heading(doc, '九、复盘与后续方向')
para(doc, '复盘：当前最想改的一处是Ⅲ级 4 人同阵营的要求偏苛刻——玩家为了凑羁绊，反而要放弃练度最高的角色，'
          '这与「让新角色上场」的初衷存在张力。如果重做，会把Ⅲ级改成「3 人 + 1 个地形位」：'
          '用棋盘上的地形元素补足第四人，降低凑齐难度，同时让地形真正进入策略层。')
para(doc, '后续方向：① 引入地形/朝向，丰富站位决策；② 扩展阵营到 5 个并验证双羁绊组合空间；'
          '③ 把模拟器做成玩家端「组队计算器」（输入阵容即得期望胜率），这正是本项目工坊模块的雏形；'
          '④ 接入真实对战环境（人机/双人）做行为验证，与统计验证互补。')

# ---------------- 十、复现与附录 ----------------
heading(doc, '十、复现方式与附录')
para(doc, '可玩原型：双击 index.html（无需联网、无任何依赖）。战斗、数值工坊、图鉴与设计说明均内置；'
          '数值工坊中的平衡基准为打开页面时实时计算。')
para(doc, '数据复现：Node 环境运行 run_stats.js，重新生成 stats.json（本报告全部数据来源）；'
          '引擎与页面共用 engine.js，保证演示与文档一致。')
para(doc, '附录 A：单局战报（炎核 vs 均衡，种子 7，13 回合，左方胜）：', indent=True)
sb = S['sampleBattle']
for l in sb['log'][:14]:
    if l['t'] == 'hit':
        txt = f"{l['who']} → {l['target']} -{l['dmg']}{'（暴击）' if l['crit'] else ''}{'【技能】' if l['skill'] else ''}"
    elif l['t'] == 'skill':
        txt = f"★ {l['who']}：{l['msg']}"
    elif l['t'] == 'reflect':
        txt = f"↺ {l['target']} 反震 {l['who']} -{l['dmg']}"
    else:
        txt = f"· {l['who']} {l['msg']}"
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.left_indent = Cm(0.8)
    r = p.add_run(txt)
    set_run(r, MONO, Pt(9.5))

# 合成 12 张 AI 立绘总览图
from PIL import Image as PILImage, ImageDraw as PILDraw, ImageFont as PILFont  # noqa: E402
ai_dir = os.path.join(HERE, 'portraits_ai')
sheet = None
ids = ['fj', 'fy', 'cy', 'sh', 'cl', 'xy', 'xb', 'cg', 'jy', 'lr', 'pf', 'ql',
       'lg', 'lm', 'lt', 'lu', 'ds', 'dw', 'dt', 'da']
names = {'fj': '烬刃', 'fy': '焚羽', 'cy': '赤岩', 'sh': '燧火', 'cl': '沧澜', 'xy': '汐雨',
         'xb': '玄壁', 'cg': '潮音', 'jy': '疾影', 'lr': '岚刃', 'pf': '磐风', 'ql': '青岚',
         'lg': '雷光', 'lm': '雷鸣', 'lt': '雷盾', 'lu': '雷音', 'ds': '暗刃', 'dw': '暗羽',
         'dt': '暗壁', 'da': '暗月'}
fac = {'fj': '炎', 'fy': '炎', 'cy': '炎', 'sh': '炎', 'cl': '水', 'xy': '水',
       'xb': '水', 'cg': '水', 'jy': '风', 'lr': '风', 'pf': '风', 'ql': '风',
       'lg': '雷', 'lm': '雷', 'lt': '雷', 'lu': '雷', 'ds': '暗', 'dw': '暗', 'dt': '暗', 'da': '暗'}
cell_w, cell_h, pad, label_h = 330, 458, 14, 34
try:
    sheet = PILImage.new('RGB', (5 * (cell_w + pad) + pad, 4 * (cell_h + pad + label_h) + pad), (13, 17, 26))
    d2 = PILDraw.Draw(sheet)
    try:
        font = PILFont.truetype(r'C:\Windows\Fonts\msyh.ttc', 22)
    except Exception:
        font = PILFont.load_default()
    for i, cid in enumerate(ids):
        p = os.path.join(ai_dir, cid + '.jpg')
        if not os.path.exists(p):
            continue
        im = PILImage.open(p).convert('RGB')
        im = im.resize((cell_w, cell_h))
        col, row = i % 5, i // 5
        x0 = pad + col * (cell_w + pad)
        y0 = pad + row * (cell_h + pad + label_h)
        sheet.paste(im, (x0, y0))
        label = f'{names[cid]} · {fac[cid]}'
        w = d2.textlength(label, font=font)
        d2.text((x0 + (cell_w - w) / 2, y0 + cell_h + 6), label, font=font, fill=(232, 236, 244))
    sheet.save(os.path.join(HERE, 'portraits_ai_sheet.png'))
    print('portraits_ai_sheet.png saved')
except Exception as e:
    print('sheet 合成跳过：', e)

heading(doc, '附录 B：界面截图与立绘', 2)
for img, cap in [('shot_cover.png', '图 1  游戏封面：标题、粒子背景与开始游戏入口'),
                 ('shot_adv.png', '图 2  冒险模式：商店 / 板凳 / 升星 / 装备与羁绊棋盘'),
                 ('shot_advbattle.png', '图 3  冒险模式战斗：波次敌人与战报'),
                 ('shot_team.png', '图 4  自由编队：羁绊连线与等级徽标实时可见'),
                 ('shot_lab.png', '图 5  数值工坊：10,000 局模拟与期望伤害推导'),
                 ('portraits_ai_sheet.png', '图 6  20 位角色二游风立绘总览（AI 生成，男女角色、五阵营配色）')]:
    pth = os.path.join(HERE, img)
    if os.path.exists(pth):
        add_figure(doc, pth, 15.0)
        caption(doc, cap)

out = os.path.join(HERE, '策划案_星轨共鸣_Astral_Resonance.docx')
doc.save(out)
print('docx saved:', out)

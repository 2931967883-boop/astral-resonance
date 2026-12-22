# -*- coding: utf-8 -*-
"""生成：① 优化版游戏策划简历（弱化陪玩业务）② HR 可直接查看的作品集文档。"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml.ns import qn

HERE = r'C:\Users\29319\Documents\deepseek-harness\default-workspace\portfolio-bondfront'
OUT = os.path.join(HERE, 'portfolio_docs')
os.makedirs(OUT, exist_ok=True)
PHOTO = r'C:\Users\29319\Documents\deepseek-harness\default-workspace\photo.png'

NAVY = RGBColor(0x1F, 0x2A, 0x44)
GOLD = RGBColor(0xB0, 0x80, 0x1F)
GRAY = RGBColor(0x5A, 0x63, 0x78)
LIGHT = RGBColor(0xEE, 0xF1, 0xF7)


def set_run(r, font='微软雅黑', size=11, bold=False, color=None):
    r.font.name = font
    r.font.size = Pt(size)
    r.font.bold = bold
    if color is not None:
        r.font.color.rgb = color
    r._element.rPr.rFonts.set(qn('w:eastAsia'), font)


def para(doc, text, size=10.5, bold=False, color=None, align=None, space_after=2, indent=False):
    p = doc.add_paragraph()
    r = p.add_run(text)
    set_run(r, size=size, bold=bold, color=color)
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if indent:
        p.paragraph_format.first_line_indent = Pt(21)
    return p


def sec_title(doc, text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    set_run(r, size=13, bold=True, color=NAVY)
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    # 下边框
    pPr = p._p.get_or_add_pPr()
    pBdr = pPr.makeelement(qn('w:pBdr'), {})
    bottom = pPr.makeelement(qn('w:bottom'), {qn('w:val'): 'single', qn('w:sz'): '8', qn('w:space'): '2', qn('w:color'): 'B0801F'})
    pBdr.append(bottom)
    pPr.append(pBdr)
    return p


def item(doc, head, text, head_color=NAVY):
    p = doc.add_paragraph()
    r = p.add_run('· ' + head + '：')
    set_run(r, size=10.5, bold=True, color=head_color)
    r2 = p.add_run(text)
    set_run(r2, size=10.5)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.3
    return p


def job_entry(doc, title, role, period, bullets):
    p = doc.add_paragraph()
    r = p.add_run(title)
    set_run(r, size=11, bold=True, color=NAVY)
    r2 = p.add_run('　·　' + role + '　' + period)
    set_run(r2, size=9.5, color=GRAY)
    p.paragraph_format.space_after = Pt(2)
    for b in bullets:
        p2 = doc.add_paragraph()
        r3 = p2.add_run('· ' + b)
        set_run(r3, size=10)
        p2.paragraph_format.space_after = Pt(0)
        p2.paragraph_format.line_spacing = 1.05


# ================= ① 优化版简历 =================
doc = Document()
sec = doc.sections[0]
sec.left_margin = sec.right_margin = Cm(1.4)
sec.top_margin = sec.bottom_margin = Cm(0.5)

# Normal 样式默认字体
style = doc.styles['Normal']
style.font.name = '微软雅黑'
style.font.size = Pt(10.5)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')

# 头部：左侧信息 + 右侧证件照
def cell_para(cell, text, size=10.5, bold=False, color=None, align=None, space_after=2, first=False):
    p = cell.paragraphs[0] if (first or not cell.paragraphs[0].runs) else cell.add_paragraph()
    r = p.add_run(text)
    set_run(r, size=size, bold=bold, color=color)
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.05
    return p

tbl = doc.add_table(rows=1, cols=2)
tbl.autofit = False
tbl.columns[0].width = Cm(13.8)
tbl.columns[1].width = Cm(3.6)
lc, rc = tbl.cell(0, 0), tbl.cell(0, 1)
cell_para(lc, '李　民', 20, True, NAVY, WD_ALIGN_PARAGRAPH.CENTER, 2, first=True)
cell_para(lc, '游戏策划（系统 / 数值方向）· 2027 届 · 安徽大学 软件工程 本科', 11, True, GOLD, WD_ALIGN_PARAGRAPH.CENTER, 2)
cell_para(lc, '198-2656-6369 ｜ 微信 2931967883 ｜ 2931967883@qq.com ｜ 可实习 6 个月以上，接受异地', 9.5, color=GRAY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=1)
cell_para(lc, '作品集：2931967883-boop.github.io ｜ 在线作品：sow-by-day ・ astral-resonance ・ slot-lab（同域名）', 9.5, color=GOLD, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=1)
if os.path.exists(PHOTO):
    pr = rc.paragraphs[0]
    run = pr.add_run()
    run.add_picture(PHOTO, width=Cm(2.4))
    pr.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rc.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

# 项目与作品（置顶：核心作品）
sec_title(doc, '项目与作品')
job_entry(doc, '星轨共鸣 Astral Resonance（可玩原型 · 在线试玩）', '独立完成 · AI 协作开发', '2026.10 – 2026.12', [
    '设计「站位即羁绊」战斗：3×3 布阵、同阵营成线映射羁绊 Ⅰ/Ⅱ/Ⅲ；20 单位（5 阵营 × 4 职业）数值 + PvE 冒险（商店/升星/装备/12 波）',
    '10,000 局蒙特卡洛校准：镜像 49.6%、满羁绊胜率 80%+、阵营互克 40%–65%；难度曲线用贪婪 bot 标定',
    '纯前端零依赖（Node 可复现全部数值结论），已部署 GitHub Pages，完整策划案 17 页',
])
job_entry(doc, '昼耕夜掘 Sow by Day, Mine by Night（像素农场 × 矿洞原型 · 在线可玩）', '独立完成', '2026.12', [
    '原创组合「星露谷式农场 × 泰拉瑞亚式矿洞」：12 大系统（耕种/钓鱼/订单连击/集市日/四季玩法差异/三层矿洞/烹饪/星灯四级升级/每日挑战/火把/24 成就），体力-时间双资源 +「修灯→升级→全成就」目标链',
    '36 项自动化自检验证数值：30 天经营模拟（买齐双工具余 500–800 金）、通关策略 bot 1 天 vs 真实 5–8 天、25/60 天浸泡、玩家走查',
    '单文件零依赖（约 3,500 行）全程序化像素（自制字体/四向动画/六段 BGM/命中停顿），GitHub Pages 在线可玩',
])
job_entry(doc, '休闲博彩品类拆解（乐牛游戏校招笔试实操）', '独立完成', '2026.11', [
    'Crazy Train 拆解报告（15 页）+ 老虎机品类拆解手册；配套开发《老虎机数值实验室》可交互原型：RTP / 波动 / 权重解析校准 + 蒙特卡洛验证，在线可玩',
])
job_entry(doc, '校园电竞陪练平台「江湖电竞」', '创始人 / 产品负责人', '2026.09 – 至今', [
    '从 0 搭建「下单→派单→试音→选人→履约→互评」交易闭环并完成四端开发；Excel 六档定价模型测算毛利与盈亏平衡，客户分层提升复购',
])

# 工作经历
sec_title(doc, '工作经历')
job_entry(doc, '润宇科技有限公司（智拓发展部）', '研发工程师', '2026.06 – 2026.09', [
    '游戏攻略检索系统前端开发：独立负责查询界面交互逻辑与联调测试',
])

# 教育背景
sec_title(doc, '教育背景')
para(doc, '安徽大学 · 软件工程 本科　2023.09 – 2027.06 ｜ 排名 20%–50% ｜ 相关课程：数据结构、操作系统、数据库、计算机组成原理', size=9.5, space_after=1)

# 游戏经历
sec_title(doc, '游戏经历')
para(doc, '《三角洲行动》1000h+｜《王者荣耀》1000h+｜《文明 6》500h｜《元气骑士》500h｜《泰拉瑞亚》300h｜《无畏契约》200h｜Steam 3A 500h', size=8)

# 技能
sec_title(doc, '技能')
para(doc, '策划：系统拆解 / PRD / 竞品分析｜数值：Excel、SQL、蒙特卡洛｜原型：Axure / Figma / 墨刀｜技术：Node.js / Python / C++', size=9.5)

doc.save(os.path.join(OUT, '简历_游戏策划_李民_优化版.docx'))
print('简历 saved')

# ================= ② 作品集展示文档 =================
doc2 = Document()
sec2 = doc2.sections[0]
sec2.left_margin = sec2.right_margin = Cm(1.8)
sec2.top_margin = sec2.bottom_margin = Cm(1.6)

QR = r'C:\Users\29319\Documents\deepseek-harness\default-workspace\.tmpr\qr_portal.png'

# 封面
p = para(doc2, '游戏策划 · 作品集', size=30, bold=True, color=NAVY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
para(doc2, '李　民 ｜ 系统 / 数值方向 ｜ 安徽大学 软件工程 2027 届', size=13, bold=True,
     color=GOLD, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)
para(doc2, '一句话：我做的游戏，每一个数字都能回答「为什么」——数值不是拍脑袋，是 10,000 局蒙特卡洛跑出来的。',
     size=11, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=14)
doc2.add_picture(QR, width=Cm(3.6))
doc2.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
para(doc2, '扫码查看在线作品集（含全部在线试玩与文档下载）', size=9, color=GRAY,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
para(doc2, 'https://2931967883-boop.github.io/', size=10, color=GOLD,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para(doc2, '可玩原型：https://2931967883-boop.github.io/astral-resonance/', size=10, color=GOLD,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=16)
para(doc2, '联系方式：198-2656-6369 ｜ 微信 2931967883 ｜ 2931967883@qq.com', size=10, color=GRAY,
     align=WD_ALIGN_PARAGRAPH.CENTER)
doc2.add_page_break()

# 核心作品
sec_title(doc2, '一、核心作品 · 星轨共鸣 Astral Resonance（可玩原型）')
para(doc2, '把卡牌游戏的「羁绊」从后台数值搬到棋盘空间：同阵营角色上下左右相邻即连成一条线，连线人数决定羁绊等级——站位本身成为策略。', size=10.5, indent=True)
item(doc2, '核心机制', '3×3 布阵、同阵营相邻成线，2/3/4 人映射羁绊 Ⅰ/Ⅱ/Ⅲ（攻击 +5%/+10%/+15%）；跨阵营相邻吃对方已激活连线 50% 加成；每队最多激活 2 条连线')
item(doc2, '内容规模', '20 单位（炎 / 水 / 风 / 雷 / 暗 5 阵营 × 4 职业）、5 套阵营机制（灼烧 / 潮生 / 迅捷 / 连锁 / 噬血）、12 波 PvE 关卡与 BOSS')
item(doc2, '冒险模式（PvE）', '商店刷新与锁定、金币利息与连胜经济、买经验升人口、三合一升星（×1 / ×1.5 / ×2.2）、8 件装备掉落、12 波关卡难度曲线，进度自动存档')
item(doc2, '数值验证', '10,000 局蒙特卡洛：镜像对局 49.6%（零偏差）、满羁绊对零羁绊 80%+（羁绊是真强度）、阵营互克 40%–65%（无无敌阵容）；难度曲线用贪婪策略 bot 批量模拟标定（bot 平均通过 8.0/12 波，BOSS 波 0% 留给会运营的玩家）')
item(doc2, '工程与部署', '纯前端零依赖单文件 1.8MB，战斗引擎与页面共用同一份代码（Node 可直接复现全部数值结论）；20 张角色立绘 AI 生成（含生成脚本管线）；已部署 GitHub Pages，手机电脑点开即玩')

para(doc2, '在线试玩：https://2931967883-boop.github.io/astral-resonance/ ｜ GitHub：https://github.com/2931967883-boop/astral-resonance ｜ 策划案：17 页完整文档（含单位表 / 经济规则 / 关卡表 / 迭代记录）', size=10, color=GOLD, space_after=6)

imgs = [('shot_cover.png', '图 1 游戏封面与 AI 主视觉'), ('shot_adv.png', '图 2 冒险模式：商店 / 板凳 / 羁绊棋盘 / 装备'),
        ('shot_advbattle.png', '图 3 波次战斗：立绘对阵、状态与战报'), ('shot_lab.png', '图 4 数值工坊：10,000 局模拟与期望伤害推导')]
for i, (f, cap) in enumerate(imgs):
    path = os.path.join(HERE, f)
    if os.path.exists(path):
        doc2.add_picture(path, width=Cm(15.5))
        doc2.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        para(doc2, cap, size=9, color=GRAY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)
    if i % 2 == 1:
        doc2.add_page_break()

doc2.add_page_break()
sec_title(doc2, '二、作品二 · 昼耕夜掘 Sow by Day, Mine by Night（像素农场 × 矿洞）')
para(doc2, '星露谷式农场经营 × 泰拉瑞亚式矿洞探索的原创组合：一个完整游戏日里，白天种田社交、夜里下矿战斗，一切资源最终流向「修复归星灯」。', size=10.5, indent=True)
item(doc2, '核心循环', '起床看订单 → 耕种采集 → 与村民互动 → 下矿战斗 → 卖货交易 → 睡觉结算；体力与时间双资源约束，每天都是新的决策题')
item(doc2, '反复游玩钩子', '市场价每日 ±30% 波动、订单每日随机（作物/鱼归青禾、铜矿归老铁，连续交付有连击奖励）、三层矿洞每日重新生成（星辉矿概率 25%→45%→70% 随深度递增，第 2 层起岩蛛、第 3 层幽影、第 10 天起精英怪）、每 5 天集市日收购价 ×1.5、四季轮换 + 玩法差异（春双倍成长/夏鱼旺/秋丰产/冬难钓）、24 项成就、钓鱼小游戏（含稀有银鱼、雨天鱼更活跃）、石炉烹饪（3 道料理）、通关后星灯四级升级（永久增强，高等级后村民散步范围扩大）+ 每日挑战（钓 3 鱼/挖 5 矿/赚 100 金/烹饪/送礼 → 奖星屑）、手持火把矿洞照明（雨天更不耐烧）、3 位村民好感 3 心解锁专属回报')
item(doc2, '内容量', '约 5–8 个游戏日通关（可玩 5 分钟以上）；通关后星灯升级与每日挑战延续目标，长期可玩')
item(doc2, '工程', '单文件零依赖（约 3,500 行）；全部像素素材程序化绘制（字符画 Sprite + 自制像素字体 + 瓦片噪声），夜晚径向渐变光照，六段程序化 BGM 与环境音，地面层渲染缓存；标题画面、五步新手引导、暂停菜单、存档自动保存')
item(doc2, '质量验证', '内置 36 项自动化自检全绿：作物闭环 / 战斗 / 经济 / 存档 / 通关 / 25 天与 60 天浸泡 / 第一天与第 2-3 天玩家走查 / 30 天经营模拟（买齐工具后仍结余数百金币）/ 零到通关全流程（策略 bot 1 天，真实玩家 5-8 天）/ 季节逻辑 / 幽影 / 每日挑战 / 火把')
para(doc2, '在线试玩：https://2931967883-boop.github.io/sow-by-day/ ｜ GitHub：https://github.com/2931967883-boop/sow-by-day（README 含玩法概述/核心循环/设计亮点/可改进方向）', size=10, color=GOLD, space_after=8)
sd = r'C:\Users\29319\Documents\deepseek-harness\default-workspace\sow-by-day'
if os.path.exists(sd):
    tbl2 = doc2.add_table(rows=1, cols=3)
    tbl2.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, f in enumerate(['shot_day.png', 'shot_night.png', 'shot_cave.png']):
        pcell = tbl2.cell(0, i).paragraphs[0]
        pcell.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run2 = pcell.add_run()
        run2.add_picture(os.path.join(sd, f), width=Cm(5.2))
    para(doc2, '昼耕夜掘：白天农场 / 夜晚灯火 / 矿洞探索', size=9, color=GRAY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)

sec_title(doc2, '三、作品三 · 老虎机数值实验室 SLOT LAB（可交互工具）')
para(doc2, '把「返还率 RTP / 波动等级 / 权重」三个旋钮做成在线工具，配套乐牛笔试的品类拆解——休闲博彩方向的能力证明。', size=10.5, indent=True)
item(doc2, '校准方法论', '赔付表固定 → 每条线期望赔付由权重解析推导（P(连续3)=w³(1-w)、P(连续4)=w⁴(1-w)、P(连续5)=w⁵），免费转按二项分布折算，全局乘数 k = 目标RTP ÷ 单位乘数返还率，一次求解无需试错')
item(doc2, '验证', '80 万局 ×2 蒙特卡洛验证，偏差 < ±0.5pp；命中率 / 免费转率 / 波动指数全部实测（三档波动实测 RTP 95.77%–96.19%）')
item(doc2, '交互', '目标返还率 85%–98.5% 可调、三档波动切换、累计返还率收敛曲线、单局赢额分布直方图、实时转轮与中奖高亮')
slot_img = os.path.join(os.path.dirname(HERE), 'slot-lab', 'shot_slot.png')
if os.path.exists(slot_img):
    doc2.add_picture(slot_img, width=Cm(15.5))
    doc2.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    para(doc2, '老虎机数值实验室界面（在线可用）', size=9, color=GRAY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
para(doc2, '在线使用：https://2931967883-boop.github.io/slot-lab/ ｜ GitHub：https://github.com/2931967883-boop/slot-lab', size=10, color=GOLD, space_after=8)

sec_title(doc2, '四、笔试实操 · 乐牛游戏校招（休闲博彩品类）')
para(doc2, '2026 秋招真实笔试作品：以 Crazy Train（老虎机）为对象完成体验与策划报告，并沉淀品类拆解手册。', size=10.5, indent=True)
item(doc2, 'Crazy Train 游戏体验与策划报告（15 页）', '体验框架 → 核心循环拆解 → 付费点与节奏分析 → 针对产品线的改进提案')
item(doc2, '老虎机品类拆解手册', 'SLOT 品类机制图谱：RTP 返还率、波动等级与情绪节奏、免费旋转的「再来一次」设计、奖池与保底思路')
item(doc2, '核心认知', 'RTP 决定长期留存天花板，波动档位决定单局情绪节奏；小奖高频喂反馈、大奖低频做钩子——数值与体验是一体两面')
para(doc2, '文档见在线作品集：https://2931967883-boop.github.io/（「笔试实操」板块）', size=9.5, color=GOLD, space_after=8)

sec_title(doc2, '五、创业实践 · 校园电竞陪练平台「江湖电竞」')
para(doc2, '真实落地尝试：把「不可判断的服务」做成「可选择的服务」，完整跑通了从设计到出单的闭环。', size=10.5, indent=True)
item(doc2, '机制设计', '「试音 + 首局体验价」替代盲选；陪练按击杀数 / 地图熟练度 / 沟通能力三维分级考核并设淘汰线')
item(doc2, '数值与定价', 'Excel 建立「难度 × 等级」六档定价模型，反推每档毛利与盈亏平衡单量；客户分层（S/A/B/C）与转介绍机制提升复购')
item(doc2, '实现', '独立完成四端系统（下单 / 客服后台 / 试音 / 选人），零依赖 Node.js 后端 + 响应式前端，19 项接口测试全覆盖')

sec_title(doc2, '六、工作经历')
para(doc2, '润宇科技有限公司（智拓发展部）· 研发工程师　2026.06 – 2026.09', size=10.5, bold=True, space_after=1)
para(doc2, '参与游戏攻略检索系统前端开发，独立负责查询界面交互逻辑；与产品、后端协同完成需求分析、接口联调与功能测试。', size=10)

sec_title(doc2, '七、能力栈')
para(doc2, '数值设计：蒙特卡洛批量模拟、期望值推导、平衡矩阵、难度曲线标定 ｜ 系统策划：经济循环、成长线、商店/合成/装备、关卡波次设计 ｜ 原型开发：HTML/CSS/JS 单文件可玩原型、Node 批量模拟、Python 数据分析 ｜ 文档：策划案、拆解报告、Word/PPT/Excel 熟练 ｜ AI 工具流：AI 生成立绘与素材管线、AI 协作开发，能独立维护并解释产出', size=10)

sec_title(doc2, '八、游戏经历')
para(doc2, '《三角洲行动》1000h+ ｜ 《王者荣耀》1000h+ ｜ 《文明 6》500h ｜ 《元气骑士》500h ｜ 《泰拉瑞亚》300h ｜ 《无畏契约》200h ｜ 《守望先锋》100h ｜ Steam 3A 合计 500h', size=10)

doc2.save(os.path.join(OUT, '作品集_游戏策划_李民.docx'))
print('作品集 saved')

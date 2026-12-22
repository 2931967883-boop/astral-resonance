# -*- coding: utf-8 -*-
"""生成：游戏测试工程师（实习）定向简历 —— 结合昼耕夜掘/星轨共鸣/数值实验室的测试实践。"""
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
para('游戏测试工程师（实习）· 2027 届 · 安徽大学 软件工程 本科', 11, True, GOLD, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para('198-2656-6369 ｜ 微信 2931967883 ｜ 2931967883@qq.com ｜ 可实习 6 个月以上，接受异地', 9.5, color=GRAY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=1)
para('作品集：2931967883-boop.github.io（三个可在线试玩的作品 + 自动化测试演示）', 9.5, color=GOLD, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=1)

# ===== 专业技能 =====
sec_title('专业技能')
para('测试方法：黑盒用例设计（等价类 / 边界值 / 判定表 / 场景法）、缺陷生命周期与提单规范、功能 / 回归 / 冒烟 / 兼容性测试', 10, space_after=1)
para('自动化与脚本：Python / Node.js 编写自动化测试与数值模拟脚本；Git 版本管理、Linux 基本命令与日志排查', 10, space_after=1)
para('开发基础：C/C++（面向对象 / STL / 智能指针）、MySQL（索引 / 事务 / 隔离级别）、前端（HTML/CSS/JS）——能读懂代码并定位缺陷层次', 10, space_after=1)
para('游戏测试专长：数值平衡验证（蒙特卡洛模拟）、长时间浸泡测试、存档兼容性、桌面 / 触屏多端验证', 10, space_after=1)

# ===== 项目经历 =====
sec_title('项目经历（游戏测试实践）')
entry('昼耕夜掘（像素农场 × 矿洞 · 在线可玩）——功能 / 回归 / 稳定性测试', '独立完成', '2026.12', [
    '自研 36 项自动化自检贯穿开发全程：作物-收获闭环、存档回环、商店 / 订单 / 成就各系统功能断言，25 天与 60 天长时间浸泡稳定性验证',
    '测试中发现并修复 10+ 缺陷：旧版存档字段缺失导致加载崩溃、矿洞水晶柱碰撞穿透、非雨天雷闪状态残留、攻击冷却计数异常、钓鱼稀有分支漏判等，覆盖「崩溃 / 穿透 / 状态残留」三类典型游戏缺陷',
    '兼容性验证：桌面浏览器与触屏虚拟按键两套操作、本地与在线双环境、高低分屏显示；缺陷均有复现步骤并回归验证闭环',
])
entry('星轨共鸣（卡牌战棋 · 在线可玩）——数值 / 平衡测试', '独立完成 · AI 协作', '2026.10 – 2026.12', [
    '10,000 局蒙特卡洛对局模拟校准平衡性：镜像对局胜率 49.6%（零偏差）、羁绊强度差异实测 80%+；用贪婪策略 bot 批量模拟标定 12 波关卡难度曲线',
])
entry('老虎机数值实验室（RTP / 波动数值工具）——统计测试', '独立完成', '2026.11', [
    '80 万局 ×2 蒙特卡洛验证返还率偏差 < ±0.5pp，命中率 / 免费转率 / 波动指数全部实测——把「概率类玩法」的验证方法做成在线工具',
])
entry('润宇科技有限公司（智拓发展部）', '研发工程师 · 实习', '2026.06 – 2026.09', [
    '游戏攻略知识库系统前端开发：独立负责查询界面交互逻辑，协同完成需求分析、接口联调与功能测试，项目按期交付',
])

# ===== 教育背景 =====
sec_title('教育背景')
para('安徽大学 · 软件工程 本科　2023.09 – 2027.06 ｜ 排名 20%–50% ｜ 主修：C/C++ 程序设计、数据结构、操作系统、数据库系统原理、计算机组成原理', 9.5, space_after=1)

# ===== 游戏经历 =====
sec_title('游戏经历')
para('《三角洲行动》1000h+｜《王者荣耀》1000h+｜《文明 6》500h｜《元气骑士》500h｜《泰拉瑞亚》300h｜《无畏契约》200h——深度玩家，熟悉玩家行为路径，测试时可模拟真实玩家操作', 8.5, space_after=1)

doc.save(os.path.join(OUT, '简历_游戏测试工程师_李民.docx'))
print('游戏测试工程师简历 saved')

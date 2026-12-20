/* ============================================================
 * 《羁绊阵线 BondFront》战斗与羁绊引擎
 * 纯逻辑、无 DOM 依赖：浏览器与 Node 共用同一份代码，
 * 保证页面演示与数值文档中的数据完全一致。
 * ============================================================ */
'use strict';

const FIRE = 'fire', WATER = 'water', WIND = 'wind', THUNDER = 'thunder', DARK = 'dark', NONE = 'none';

/* ---------------- 单位图鉴（12 单位 = 3 阵营 × 2 输出 / 1 坦克 / 1 辅助） ---------------- */
const ROSTER = [
  { id: 'fj', name: '烬刃', faction: FIRE,  role: 'dps',  hp: 850,  atk: 142, spd: 96,
    skill: { name: '刃噬', kind: 'dmg', mult: 1.7, cd: 2 },
    passive: { name: '处决', desc: '攻击生命低于 30% 的目标时，伤害 ×1.3' } },
  { id: 'fy', name: '焚羽', faction: FIRE,  role: 'dps',  hp: 820,  atk: 118, spd: 110,
    skill: { name: '双翎', kind: 'dmg', mult: 0.95, hits: 2, cd: 2 },
    passive: { name: '渐燃', desc: '每次攻击后攻击力 +5%，最多叠加 3 层（持续到战斗结束）' } },
  { id: 'cy', name: '赤岩', faction: FIRE,  role: 'tank', hp: 1750, atk: 64,  spd: 78,
    skill: { name: '炽盾怒吼', kind: 'taunt', dmgMult: 0.5, extraRed: 0.30, cd: 3 },
    passive: { name: '反震', desc: '受到伤害的 8% 反弹给攻击者；自身常驻减伤 10%' } },
  { id: 'sh', name: '燧火', faction: FIRE,  role: 'sup',  hp: 760,  atk: 82,  spd: 92,
    skill: { name: '灼愈', kind: 'heal', mult: 1.3, cd: 2 },
    passive: null },
  { id: 'cl', name: '沧澜', faction: WATER, role: 'dps',  hp: 850,  atk: 124, spd: 104,
    skill: { name: '潮涌', kind: 'dmg', mult: 1.5, slow: true, cd: 2 },
    passive: { name: '减速', desc: '潮涌命中后，目标下回合速度 -30%' } },
  { id: 'xy', name: '汐雨', faction: WATER, role: 'dps',  hp: 880,  atk: 128, spd: 98,
    skill: { name: '暴雨', kind: 'dmg', mult: 1.8, cd: 2 },
    passive: { name: '锐目', desc: '暴击率 +5%' } },
  { id: 'xb', name: '玄壁', faction: WATER, role: 'tank', hp: 1700, atk: 68,  spd: 80,
    skill: { name: '潮汐壁', kind: 'tauntShield', extraRed: 0.15, cd: 3 },
    passive: { name: '坚壁', desc: '常驻减伤 15%' } },
  { id: 'cg', name: '潮音', faction: WATER, role: 'sup',  hp: 800,  atk: 78,  spd: 94,
    skill: { name: '潮生之咏', kind: 'healAll', mult: 0.55, cd: 3 },
    passive: null },
  { id: 'jy', name: '疾影', faction: WIND,  role: 'dps',  hp: 820,  atk: 120, spd: 124,
    skill: { name: '疾袭', kind: 'dmg', mult: 1.3, extra: 0.5, cd: 2 },
    passive: { name: '疾袭', desc: '疾袭有 50% 概率追加一次等额伤害' } },
  { id: 'lr', name: '岚刃', faction: WIND,  role: 'dps',  hp: 840,  atk: 128, spd: 114,
    skill: { name: '裂空', kind: 'dmg', mult: 2.0, cd: 3 },
    passive: { name: '心眼', desc: '暴击率 +8%' } },
  { id: 'pf', name: '磐风', faction: WIND,  role: 'tank', hp: 1760, atk: 74,  spd: 82,
    skill: { name: '岩守', kind: 'taunt', dmgMult: 0.5, extraRed: 0.40, cd: 3 },
    passive: { name: '磐石', desc: '常驻减伤 12%' } },
  { id: 'ql', name: '青岚', faction: WIND,  role: 'sup',  hp: 760,  atk: 84,  spd: 98,
    skill: { name: '鼓舞', kind: 'heal', mult: 1.2, buff: 0.25, cd: 2 },
    passive: { name: '鼓舞', desc: '治疗同时使目标下一次行动攻击力 +25%' } },
  /* ---- 雷阵营（连锁与节奏） ---- */
  { id: 'lg', name: '雷光', faction: THUNDER, role: 'dps',  hp: 860,  atk: 126, spd: 118, cost: 2,
    skill: { name: '雷霆', kind: 'dmg', mult: 1.9, cd: 3 },
    passive: { name: '带电', desc: '暴击率 +8%' } },
  { id: 'lm', name: '雷鸣', faction: THUNDER, role: 'dps',  hp: 820,  atk: 122, spd: 105, cost: 2,
    skill: { name: '电链', kind: 'dmg', mult: 1.3, extra: 0.3, cd: 2 },
    passive: { name: '电链', desc: '电链有 30% 概率追加一段等额伤害' } },
  { id: 'lt', name: '雷盾', faction: THUNDER, role: 'tank', hp: 1720, atk: 66,  spd: 84,  cost: 3,
    skill: { name: '雷障', kind: 'taunt', dmgMult: 0.5, extraRed: 0.30, cd: 3 },
    passive: { name: '静电', desc: '受到伤害时有 20% 概率对攻击者造成 0.3×攻击的雷电反击' } },
  { id: 'lu', name: '雷音', faction: THUNDER, role: 'sup',  hp: 780,  atk: 84,  spd: 96,  cost: 1,
    skill: { name: '雷愈', kind: 'heal', mult: 1.3, haste: true, cd: 2 },
    passive: { name: '雷愈', desc: '治疗同时使目标下回合速度 +30%' } },
  /* ---- 暗阵营（吸血与处决） ---- */
  { id: 'ds', name: '暗刃', faction: DARK, role: 'dps',  hp: 880,  atk: 134, spd: 92,  cost: 2,
    skill: { name: '噬魂', kind: 'dmg', mult: 1.6, cd: 2 },
    passive: { name: '处决', desc: '攻击生命低于 35% 的目标时，伤害 ×1.4' } },
  { id: 'dw', name: '暗羽', faction: DARK, role: 'dps',  hp: 840,  atk: 120, spd: 112, cost: 2,
    skill: { name: '暗羽', kind: 'dmg', mult: 0.9, hits: 2, cd: 2 },
    passive: { name: '渐黯', desc: '每次攻击后攻击力 +4%，最多叠加 3 层' } },
  { id: 'dt', name: '暗壁', faction: DARK, role: 'tank', hp: 1800, atk: 70,  spd: 80,  cost: 3,
    skill: { name: '暗幕', kind: 'taunt', dmgMult: 0.5, extraRed: 0.35, cd: 3 },
    passive: { name: '蚀骨', desc: '常驻减伤 15%' } },
  { id: 'da', name: '暗月', faction: DARK, role: 'sup',  hp: 780,  atk: 88,  spd: 94,  cost: 1,
    skill: { name: '月愈', kind: 'heal', mult: 1.2, shield: 0.5, cd: 2 },
    passive: { name: '月愈', desc: '治疗同时为目标附加 0.5×攻击的护盾' } },
];

const BOSS = { id: 'boss', name: '星陨巨像', faction: NONE, role: 'dps', hp: 4200, atk: 150, spd: 40,
  skill: { name: '星落', kind: 'dmg', mult: 1.5, hits: 3, cd: 3 }, passive: { name: '霸体', desc: '不受嘲讽、减速影响' } };

const DUMMY = { id: 'dummy', name: '训练木桩', faction: NONE, role: 'dummy', hp: 120000, atk: 0, spd: 0,
  skill: null, passive: null };

function getUnit(u) { return u === 20 ? BOSS : (u === 21 ? DUMMY : ROSTER[u]); }

/* ---------------- 羁绊规则 ---------------- */
const BOND_TIERS = {
  2: { lv: 'Ⅰ', atk: 0.05, desc: '同阵营 2 人相邻：攻击 +5%' },
  3: { lv: 'Ⅱ', atk: 0.10, desc: '同阵营 3 人相邻：攻击 +10%' },
  4: { lv: 'Ⅲ', atk: 0.15, desc: '同阵营 4 人相邻：攻击 +15%，并解锁阵营机制' },
};

const FACTION_MECH = {
  fire:  { name: '灼烧', desc: 'Ⅲ级解锁：每次造成伤害附带灼烧，目标每回合受到施法者攻击力 8% 的伤害，持续 2 回合（刷新不叠加）' },
  water: { name: '潮生', desc: 'Ⅲ级解锁：每个回合结束时，全队回复已损失生命的 2%' },
  wind:  { name: '迅捷', desc: 'Ⅲ级解锁：每次行动后有 9% 概率立即再行动一次（每回合最多一次）' },
  thunder: { name: '连锁', desc: 'Ⅲ级解锁：每次行动后有 20% 概率对随机敌人释放 0.4×攻击的闪电（每回合最多一次）' },
  dark:  { name: '噬血', desc: 'Ⅲ级解锁：造成的伤害有 15% 转化为对自身的治疗' },
};

const FACTION_NAME = { fire: '炎', water: '水', wind: '风', thunder: '雷', dark: '暗', none: '无' };
const ROLE_NAME = { dps: '输出', tank: '坦克', sup: '辅助', dummy: '木桩' };

/* 机制参数（集中管理，便于数值扫参） */
const MECH_PARAMS = { burn: 0.08, water: 0.02, wind: 0.09, thunder: 0.20, thunderDmg: 0.4, dark: 0.15 };

const ADJ = [[1, 3], [0, 2, 4], [1, 5], [0, 4, 6], [1, 3, 5, 7], [2, 4, 8], [3, 7], [4, 6, 8], [5, 7]];
function isAdj(a, b) { return ADJ[a].indexOf(b) >= 0; }

/* team: [{u: 单位下标, c: 格子 0-8}]，长度 1-5 */
function computeBonds(team) {
  const comps = [];
  const seen = new Set();
  for (const t of team) {
    if (seen.has(t.c)) continue;
    const fac = getUnit(t.u).faction;
    if (fac === NONE) continue;
    const cells = [t.c];
    seen.add(t.c);
    const queue = [t.c];
    while (queue.length) {
      const cur = queue.shift();
      for (const t2 of team) {
        if (t2.c === cur || seen.has(t2.c)) continue;
        if (getUnit(t2.u).faction === fac && isAdj(cur, t2.c)) {
          seen.add(t2.c); cells.push(t2.c); queue.push(t2.c);
        }
      }
    }
    comps.push({ faction: fac, cells, size: cells.length });
  }
  const sumAtk = c => c.cells.reduce((s, cell) => {
    const t = team.find(x => x.c === cell);
    return s + getUnit(t.u).atk;
  }, 0);
  comps.sort((a, b) => (b.size - a.size) || (sumAtk(b) - sumAtk(a)));
  const activeIdx = new Set();
  comps.forEach((c, i) => { if (c.size >= 2 && activeIdx.size < 2) activeIdx.add(i); });

  const perCell = {};
  for (const t of team) {
    const fac = getUnit(t.u).faction;
    let tier = null, active = false, mech = null, compSize = 0, ci = -1;
    for (let i = 0; i < comps.length; i++) {
      if (comps[i].cells.indexOf(t.c) >= 0) { ci = i; break; }
    }
    if (ci >= 0) {
      compSize = comps[ci].size;
      tier = BOND_TIERS[Math.min(comps[ci].size, 4)] || null;
      active = activeIdx.has(ci);
      if (active && comps[ci].size >= 4) mech = comps[ci].faction;
    }
    let atk = 0;
    if (tier && active) atk += tier.atk;
    /* 跨阵营相邻：吃到对方已激活连线的 50% 攻击加成 */
    for (const t2 of team) {
      if (t2.c === t.c || !isAdj(t.c, t2.c)) continue;
      const f2 = getUnit(t2.u).faction;
      if (f2 === fac || f2 === NONE) continue;
      let ci2 = -1;
      for (let i = 0; i < comps.length; i++) {
        if (comps[i].cells.indexOf(t2.c) >= 0) { ci2 = i; break; }
      }
      if (ci2 >= 0 && activeIdx.has(ci2) && comps[ci2].size >= 2) {
        atk += 0.5 * BOND_TIERS[Math.min(comps[ci2].size, 4)].atk;
      }
    }
    perCell[t.c] = { faction: fac, compSize, tier: tier ? tier.lv : null, active, mech, atk };
  }
  const lines = comps.map((c, i) => ({
    faction: c.faction, cells: c.cells, size: c.size,
    tier: BOND_TIERS[Math.min(c.size, 4)] ? BOND_TIERS[Math.min(c.size, 4)].lv : null,
    active: c.size >= 2 && activeIdx.has(i),
    mech: c.size >= 4 && activeIdx.has(i) ? c.faction : null,
  }));
  return { perCell, lines, cells: team.map(t => t.c) };
}

/* ---------------- 随机数（可复现） ---------------- */
function mulberry32(a) {
  return function () {
    a |= 0; a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/* ---------------- 战斗 ---------------- */
function buildSide(team) {
  const bonds = computeBonds(team);
  const fighters = team.map(t => {
    const def = getUnit(t.u);
    const b = bonds.perCell[t.c] || { atk: 0, mech: null };
    const star = Math.max(0, Math.min(2, t.star || 0));
    const starMult = [1, 1.5, 2.2][star];
    const item = t.item ? (ITEMS[t.item] || null) : null;
    let crit = 0.10;
    if (def.passive && def.passive.name === '锐目') crit += 0.05;
    if (def.passive && def.passive.name === '心眼') crit += 0.08;
    if (def.passive && def.passive.name === '带电') crit += 0.08;
    if (item) crit += item.crit || 0;
    let dmgRed = 0, reflect = 0;
    if (def.passive) {
      if (def.passive.name === '反震') { reflect = 0.10; dmgRed = 0.10; }
      if (def.passive.name === '坚壁') dmgRed = 0.15;
      if (def.passive.name === '磐石') dmgRed = 0.12;
      if (def.passive.name === '蚀骨') dmgRed = 0.15;
    }
    if (item) dmgRed += item.dmgRed || 0;
    return {
      u: t.u, cell: t.c, id: def.id, name: def.name, faction: def.faction, role: def.role, side: 0,
      star,
      hpMax: Math.round(def.hp * starMult * (1 + (item ? (item.hp || 0) : 0))),
      hp: Math.round(def.hp * starMult * (1 + (item ? (item.hp || 0) : 0))),
      atkBase: def.atk * starMult,
      atk0: def.atk * starMult * (1 + b.atk) * (1 + (item ? (item.atk || 0) : 0)),
      spd: def.spd * (1 + (item ? (item.spd || 0) : 0)), crit, critMult: 1.5,
      skillCd: 0, tauntTurns: 0, shield: item && item.shieldStart ? Math.round(def.hp * starMult * item.shieldStart) : 0,
      burnTurns: 0, burnDmg: 0, hasted: 0,
      dmgRed, extraRedTurns: 0, extraRed: 0, reflect,
      stackPct: def.passive && def.passive.name === '渐燃' ? 0.05 : (def.passive && def.passive.name === '渐黯' ? 0.04 : 0),
      stacks: 0, buffTurns: 0, buffNow: false, slowed: 0, extraActed: false, alive: true,
      dealt: 0, mech: b.mech || null, def, item,
    };
  });
  return { fighters, bonds };
}

function effAtk(f) { return f.atk0 * (1 + f.stackPct * f.stacks); }

function pickTarget(enemies) {
  const alive = enemies.filter(e => e.alive);
  const taunters = alive.filter(e => e.tauntTurns > 0 && !(e.def.passive && e.def.passive.name === '霸体'));
  const pool = taunters.length ? taunters : alive;
  if (!pool.length) return null;
  let best = pool[0];
  for (const e of pool) {
    if ((e.hp / e.hpMax) < (best.hp / best.hpMax)) best = e;
  }
  return best;
}

/* 普攻目标：50% 打血量最低者，50% 随机散布——模拟真实战棋中攻击距离与对位的分散性，
   避免全员集火造成"先杀一个 → 5v4 雪球"的过强确定性。 */
function pickBasicTarget(enemies, rng) {
  const alive = enemies.filter(e => e.alive);
  const taunters = alive.filter(e => e.tauntTurns > 0 && !(e.def.passive && e.def.passive.name === '霸体'));
  const pool = taunters.length ? taunters : alive;
  if (!pool.length) return null;
  if (rng() < 0.5) {
    let best = pool[0];
    for (const e of pool) {
      if ((e.hp / e.hpMax) < (best.hp / best.hpMax)) best = e;
    }
    return best;
  }
  return pool[Math.floor(rng() * pool.length)];
}

function dealDamage(src, dst, mult, rng, log, isSkill, dmgMul) {
  let dmg = effAtk(src) * (src.buffNow ? 1.25 : 1) * mult * (dmgMul || 1);
  dmg *= 0.7 + 0.6 * rng();
  const ratio = dst.hp / dst.hpMax;
  if (src.def.passive && src.def.passive.name === '处决' && ratio < 0.3) dmg *= 1.3;
  const isCrit = rng() < src.crit;
  if (isCrit) dmg *= src.critMult;
  const raw = Math.max(1, Math.round(dmg));
  let remaining = raw;
  if (dst.shield > 0) {
    const absorbed = Math.min(dst.shield, remaining);
    dst.shield -= absorbed;
    remaining -= absorbed;
  }
  const taken = Math.min(dst.hp, Math.round(remaining * (1 - (dst.dmgRed + dst.extraRed))));
  dst.hp -= taken;
  if (dst.hp <= 0) dst.alive = false;
  src.dealt += taken;
  /* 暗Ⅲ 噬血 / 吸血装备 */
  const lifesteal = (src.mech === 'dark' ? MECH_PARAMS.dark : 0) + (src.item ? src.item.lifesteal || 0 : 0);
  if (lifesteal > 0 && taken > 0) {
    src.hp = Math.min(src.hpMax, src.hp + Math.round(taken * lifesteal));
  }
  /* 荆棘装备 */
  if (dst.item && dst.item.thorns && taken > 0) {
    const back = Math.min(src.hp, Math.round(taken * dst.item.thorns));
    src.hp -= back;
    if (src.hp <= 0) src.alive = false;
    if (log) log.push({ t: 'reflect', who: src.name, target: dst.name, dmg: back });
  }
  /* 雷盾 静电反击 */
  if (dst.def.passive && dst.def.passive.name === '静电' && taken > 0 && rng() < 0.2) {
    const zap = Math.min(src.hp, Math.round(effAtk(dst) * 0.3));
    src.hp -= zap;
    if (src.hp <= 0) src.alive = false;
    if (log) log.push({ t: 'reflect', who: src.name, target: dst.name, dmg: zap });
  }
  if (dst.reflect > 0 && taken > 0) {
    const back = Math.min(src.hp, Math.round(raw * dst.reflect));
    src.hp -= back;
    if (src.hp <= 0) src.alive = false;
    if (log) log.push({ t: 'reflect', who: src.name, target: dst.name, dmg: back });
  }
  if (src.mech === 'fire' && taken > 0) {
    dst.burnTurns = 2;
    dst.burnDmg = Math.max(1, Math.round(effAtk(src) * MECH_PARAMS.burn));
  }
  if (src.stackPct > 0 && src.stacks < 3 && taken > 0) {
    src.stacks += 1;
  }
  if (log) log.push({ t: 'hit', who: src.name, target: dst.name, dmg: taken, crit: isCrit, skill: !!isSkill });
  return taken;
}

function act(fighter, enemies, allies, rng, log, dmgMul) {
  fighter.buffNow = fighter.buffTurns > 0;
  fighter.buffTurns = 0;
  const def = fighter.def;
  const skill = def.skill;

  /* 坦克 · 嘲讽 */
  if (fighter.role === 'tank' && skill && skill.kind === 'taunt' && fighter.skillCd === 0) {
    fighter.tauntTurns = 2;
    fighter.extraRed = skill.extraRed;
    fighter.extraRedTurns = 2;
    fighter.skillCd = skill.cd;
    const t = pickTarget(enemies);
    if (t && t.alive) dealDamage(fighter, t, skill.dmgMult, rng, log, true, dmgMul);
    if (log) log.push({ t: 'skill', who: fighter.name, msg: '嘲讽全场（2 回合）' });
    return;
  }
  /* 坦克 · 护盾 */
  if (fighter.role === 'tank' && skill && skill.kind === 'tauntShield' && fighter.skillCd === 0) {
    fighter.tauntTurns = 2;
    fighter.extraRed = skill.extraRed;
    fighter.extraRedTurns = 2;
    fighter.skillCd = skill.cd;
    const amt = 120 + Math.round(effAtk(fighter) * 1.0);
    fighter.shield += amt;
    if (log) log.push({ t: 'skill', who: fighter.name, msg: `潮汐壁：嘲讽 +${amt} 护盾` });
    return;
  }
  /* 输出 · 技能 */
  if (fighter.role === 'dps' && skill && fighter.skillCd === 0) {
    fighter.skillCd = skill.cd;
    const t = pickBasicTarget(enemies, rng);
    if (t && t.alive) {
      if (skill.hits === 2) {
        dealDamage(fighter, t, skill.mult, rng, log, true, dmgMul);
        if (t.alive) dealDamage(fighter, t, skill.mult, rng, log, true, dmgMul);
      } else {
        dealDamage(fighter, t, skill.mult, rng, log, true, dmgMul);
        if (skill.extra && rng() < skill.extra && t.alive) {
          dealDamage(fighter, t, skill.mult, rng, log, true, dmgMul);
          if (log) log.push({ t: 'info', who: fighter.name, msg: '疾袭连击！' });
        }
      }
      if (skill.slow && t.alive && !(t.def.passive && t.def.passive.name === '霸体')) t.slowed = 1;
      if (log) log.push({ t: 'skill', who: fighter.name, msg: skill.name });
    }
    return;
  }
  /* 辅助 · 治疗 */
  if (fighter.role === 'sup' && skill && fighter.skillCd === 0) {
    const hurt = allies.filter(a => a.alive && a.hp < a.hpMax);
    if (hurt.length) {
      fighter.skillCd = skill.cd;
      if (skill.kind === 'healAll') {
        let total = 0;
        for (const a of allies) {
          if (!a.alive) continue;
          const amt = Math.min(a.hpMax - a.hp, Math.round(effAtk(fighter) * skill.mult));
          a.hp += amt; total += amt;
        }
        if (log) log.push({ t: 'skill', who: fighter.name, msg: `群疗 +${total}` });
      } else {
        let worst = hurt[0];
        for (const a of hurt) if ((a.hp / a.hpMax) < (worst.hp / worst.hpMax)) worst = a;
        const amt = Math.min(worst.hpMax - worst.hp, Math.round(effAtk(fighter) * skill.mult));
        worst.hp += amt;
        if (skill.buff) worst.buffTurns = 1;
        if (skill.haste) worst.hasted = 1;
        if (skill.shield) worst.shield += Math.max(1, Math.round(effAtk(fighter) * skill.shield));
        if (log) log.push({ t: 'skill', who: fighter.name, msg: `治疗 ${worst.name} +${amt}` });
      }
      return;
    }
  }
  /* 普攻（辅助普攻 0.8×） */
  const t = pickBasicTarget(enemies, rng);
  if (t && t.alive) {
    dealDamage(fighter, t, fighter.role === 'sup' ? 0.8 : 1.0, rng, log, false, dmgMul);
  }
}

function endRound(side) {
  for (const f of side.fighters) {
    if (f.alive && f.burnTurns > 0) {
      f.hp = Math.max(0, f.hp - f.burnDmg);
      if (f.hp <= 0) f.alive = false;
      f.burnTurns -= 1;
    }
  }
  const hasWater = side.fighters.some(f => f.alive && f.mech === 'water');
  if (hasWater) {
    for (const f of side.fighters) {
      if (f.alive && f.hp < f.hpMax) {
        f.hp = Math.min(f.hpMax, f.hp + Math.round((f.hpMax - f.hp) * MECH_PARAMS.water));
      }
    }
  }
  for (const f of side.fighters) {
    if (f.alive && f.item && f.item.regen) {
      f.hp = Math.min(f.hpMax, f.hp + Math.round(f.hpMax * f.item.regen));
    }
  }
  for (const f of side.fighters) {
    f.extraActed = false;
    if (f.slowed > 0) f.slowed -= 1;
    if (f.hasted > 0) f.hasted -= 1;
    if (f.tauntTurns > 0) f.tauntTurns -= 1;
    if (f.extraRedTurns > 0) {
      f.extraRedTurns -= 1;
      if (f.extraRedTurns === 0) f.extraRed = 0;
    }
  }
}

function simulate(teamA, teamB, seed, maxRounds = 30) {
  const rng = mulberry32(seed);
  const A = buildSide(teamA);
  const B = buildSide(teamB);
  A.fighters.forEach(f => f.side = 0);
  B.fighters.forEach(f => f.side = 1);
  const log = [];
  let rounds = 0;
  let winner = 'draw';

  for (rounds = 1; rounds <= maxRounds; rounds++) {
    // 加时规则：第 12 回合起双方伤害每回合递增 2%，防止双奶阵容无限僵持
    const dmgMul = 1 + Math.max(0, rounds - 12) * 0.02;
    const order = [...A.fighters, ...B.fighters].filter(f => f.alive);
    // Fisher-Yates 洗牌打破同速度的先后手偏差，再按速度/攻击力稳定排序
    for (let i = order.length - 1; i > 0; i--) {
      const j = Math.floor(rng() * (i + 1));
      [order[i], order[j]] = [order[j], order[i]];
    }
    order.sort((x, y) =>
        (y.spd * (y.slowed > 0 ? 0.7 : 1) * (y.hasted > 0 ? 1.3 : 1)) - (x.spd * (x.slowed > 0 ? 0.7 : 1) * (x.hasted > 0 ? 1.3 : 1)) ||
        (effAtk(y) - effAtk(x)) || (x.u - y.u));
    for (const f of order) {
      if (!f.alive) continue;
      const enemies = (f.side === 0 ? B.fighters : A.fighters).filter(e => e.alive);
      const allies = (f.side === 0 ? A.fighters : B.fighters).filter(e => e.alive);
      act(f, enemies, allies, rng, log, dmgMul);
      if (f.alive && f.mech === 'wind' && !f.extraActed && rng() < MECH_PARAMS.wind) {
        f.extraActed = true;
        act(f, enemies, allies, rng, log, dmgMul);
        if (log) log.push({ t: 'info', who: f.name, msg: '迅捷：再行动一次' });
      }
      if (f.alive && f.mech === 'thunder' && !f.extraActed && rng() < MECH_PARAMS.thunder) {
        f.extraActed = true;
        const pool = enemies.filter(e => e.alive);
        if (pool.length) {
          const tgt = pool[Math.floor(rng() * pool.length)];
          dealDamage(f, tgt, MECH_PARAMS.thunderDmg, rng, log, true, dmgMul);
          if (log) log.push({ t: 'info', who: f.name, msg: `连锁闪电 → ${tgt.name}` });
        }
      }
      if (!enemies.some(e => e.alive) || !allies.some(e => e.alive)) break;
    }
    endRound(A);
    endRound(B);
    const aAlive = A.fighters.some(f => f.alive);
    const bAlive = B.fighters.some(f => f.alive);
    if (!aAlive && !bAlive) { winner = 'draw'; break; }
    if (!bAlive) { winner = 'A'; break; }
    if (!aAlive) { winner = 'B'; break; }
  }

  return {
    winner, rounds, log,
    aAlive: A.fighters.filter(f => f.alive).length,
    bAlive: B.fighters.filter(f => f.alive).length,
    dmgA: A.fighters.reduce((s, f) => s + f.dealt, 0),
    dmgB: B.fighters.reduce((s, f) => s + f.dealt, 0),
  };
}

function battleStats(teamA, teamB, n, seed0 = 42) {
  let winA = 0, winB = 0, draw = 0, roundSum = 0, dmgSum = 0;
  for (let i = 0; i < n; i++) {
    const r = simulate(teamA, teamB, seed0 + i);
    roundSum += r.rounds;
    dmgSum += r.dmgA;
    if (r.winner === 'A') winA++;
    else if (r.winner === 'B') winB++;
    else draw++;
  }
  return {
    n, winRate: winA / n, loseRate: winB / n, drawRate: draw / n,
    avgRounds: roundSum / n, avgDamageA: dmgSum / n,
  };
}

/* ---------------- 预设阵型 ---------------- */
const PRESETS = {
  balance:   { label: '均衡队（混编·无羁绊）', team: [{ u: 0, c: 0 }, { u: 5, c: 2 }, { u: 8, c: 4 }, { u: 2, c: 6 }, { u: 3, c: 8 }] },
  firecore:  { label: '炎核队（Ⅲ级羁绊）', team: [{ u: 0, c: 1 }, { u: 1, c: 3 }, { u: 2, c: 4 }, { u: 3, c: 5 }, { u: 8, c: 7 }] },
  watercore: { label: '水核队（Ⅲ级羁绊）', team: [{ u: 4, c: 1 }, { u: 5, c: 3 }, { u: 6, c: 4 }, { u: 7, c: 5 }, { u: 0, c: 7 }] },
  windcore:  { label: '风核队（Ⅲ级羁绊）', team: [{ u: 8, c: 1 }, { u: 9, c: 3 }, { u: 10, c: 4 }, { u: 11, c: 5 }, { u: 4, c: 7 }] },
  thundercore: { label: '雷核队（Ⅲ级羁绊）', team: [{ u: 12, c: 1 }, { u: 13, c: 3 }, { u: 14, c: 4 }, { u: 15, c: 5 }, { u: 0, c: 7 }] },
  darkcore:  { label: '暗核队（Ⅲ级羁绊）', team: [{ u: 16, c: 1 }, { u: 17, c: 3 }, { u: 18, c: 4 }, { u: 19, c: 5 }, { u: 8, c: 7 }] },
  dual:      { label: '双羁绊队（Ⅰ+Ⅱ）', team: [{ u: 0, c: 0 }, { u: 1, c: 1 }, { u: 4, c: 3 }, { u: 6, c: 4 }, { u: 7, c: 7 }] },
  firemix:   { label: '炎阵容·无羁绊对照', team: [{ u: 0, c: 0 }, { u: 1, c: 2 }, { u: 8, c: 4 }, { u: 2, c: 6 }, { u: 3, c: 8 }] },
  watermix:  { label: '水阵容·无羁绊对照', team: [{ u: 4, c: 0 }, { u: 5, c: 2 }, { u: 0, c: 4 }, { u: 6, c: 6 }, { u: 7, c: 8 }] },
  windmix:   { label: '风阵容·无羁绊对照', team: [{ u: 8, c: 0 }, { u: 9, c: 2 }, { u: 4, c: 4 }, { u: 10, c: 6 }, { u: 11, c: 8 }] },
  dummy:     { label: '训练木桩', team: [{ u: 21, c: 4 }] },
};

/* ---------------- v2：升星 / 装备 / 经济 / 关卡 ---------------- */
const STAR_MULT = [1, 1.5, 2.2];

/* 单位费用：1 费池保证前期有输出可买，3 费池为坦克 */
const COST = { fy: 1, jy: 1, lm: 1, dw: 1, lu: 1, da: 1, ql: 1,
               fj: 2, cl: 2, xy: 2, lr: 2, lg: 2, ds: 2, xb: 2, pf: 2, sh: 2, cg: 2,
               cy: 3, lt: 3, dt: 3 };

function costOf(u) {
  const def = getUnit(u);
  if (COST[def.id] != null) return COST[def.id];
  return def.role === 'tank' ? 3 : (def.role === 'sup' ? 1 : 2);
}

const ITEMS = {
  sword:   { id: 'sword',   name: '星铁剑', atk: 0.12, desc: '攻击 +12%' },
  armor:   { id: 'armor',   name: '星钢甲', hp: 0.15,  dmgRed: 0.05, desc: '生命 +15%，减伤 +5%' },
  boots:   { id: 'boots',   name: '疾风靴', spd: 0.15, desc: '速度 +15%' },
  dagger:  { id: 'dagger',  name: '会心刃', crit: 0.10, desc: '暴击率 +10%' },
  blood:   { id: 'blood',   name: '噬血牙', lifesteal: 0.12, desc: '造成的伤害 12% 转化为治疗' },
  thorn:   { id: 'thorn',   name: '荆棘甲', thorns: 0.12, desc: '受到伤害的 12% 反弹给攻击者' },
  gem:     { id: 'gem',     name: '愈生石', regen: 0.03, desc: '每回合回复 3% 最大生命' },
  ward:    { id: 'ward',    name: '守护符', shieldStart: 0.2, desc: '开局获得 20% 最大生命的护盾' },
};

/* 经济与成长规则 */
const ECONOMY = {
  startGold: 8, startHp: 30, baseIncome: 5, interestCap: 5,
  startUnits: [0, 1, 3],                     // 初始赠送：烬刃 / 焚羽 / 燧火（炎阵营入门）
  refreshCost: 1, expCost: 2, expPerBuy: 2,
  levelExp: [0, 6, 12, 20, 30],           // 升到 1~5 级所需经验
  boardCap: [3, 4, 5, 6, 7],              // 各级上阵上限
  winGold: 5, loseGold: 2,
  streakBonus: [0, 0, 1, 1, 2, 2, 3],     // 连胜≥2 开始 +1
  starMult: STAR_MULT,
  sellRefund: 1,                          // 卖出返金币 = 费用（2 星 ×3）
  shopOdds: { 1: [70, 30, 0], 2: [70, 30, 0], 3: [55, 35, 10], 4: [35, 40, 25], 5: [20, 40, 40] },
};

function computeIncome(gold, streak, won) {
  const interest = Math.min(ECONOMY.interestCap, Math.floor(gold / 10));
  const sb = streak > 0 ? (ECONOMY.streakBonus[Math.min(streak, ECONOMY.streakBonus.length - 1)] || 0) : 0;
  const win = won ? ECONOMY.winGold : ECONOMY.loseGold;
  return ECONOMY.baseIncome + interest + sb + win;
}

/* 商店刷新：按等级的概率表随机 5 个单位 */
function rollShop(level, rng) {
  const odds = ECONOMY.shopOdds[Math.max(1, Math.min(5, level))];
  const slots = [];
  for (let i = 0; i < 5; i++) {
    const r = rng() * 100;
    const cost = r < odds[0] ? 1 : (r < odds[0] + odds[1] ? 2 : 3);
    const pool = ROSTER.filter(u => costOf(ROSTER.indexOf(u)) === cost);
    slots.push(ROSTER.indexOf(pool[Math.floor(rng() * pool.length)]));
  }
  return slots;
}

/* ---------------- PvE 关卡（12 波） ---------------- */
const WAVES = [
  { n: 1,  label: '杂兵试炼',   team: [{ u: 8, c: 4 }], drop: null },
  { n: 2,  label: '三人行',     team: [{ u: 0, c: 0 }, { u: 8, c: 6 }], drop: 'sword' },
  { n: 3,  label: '四象阵',     team: [{ u: 0, c: 0 }, { u: 4, c: 2 }, { u: 8, c: 6 }], drop: 'gem' },
  { n: 4,  label: '盾与刃',     team: [{ u: 1, c: 3 }, { u: 5, c: 5 }, { u: 8, c: 1 }], drop: 'armor' },
  { n: 5,  label: '五行压境',   team: [{ u: 2, c: 4 }, { u: 0, c: 3 }, { u: 3, c: 5 }], drop: 'dagger' },
  { n: 6,  label: '双星守望',   team: [{ u: 2, c: 4, star: 1 }, { u: 1, c: 3 }, { u: 5, c: 5 }, { u: 8, c: 1 }], drop: 'boots' },
  { n: 7,  label: '星辉连营',   team: [{ u: 0, c: 0 }, { u: 4, c: 2 }, { u: 2, c: 4, star: 1 }, { u: 3, c: 6 }, { u: 8, c: 8 }], drop: 'blood' },
  { n: 8,  label: '元素怒涛',   team: [{ u: 4, c: 0 }, { u: 5, c: 2, star: 1 }, { u: 6, c: 4, star: 1 }, { u: 7, c: 6 }, { u: 11, c: 8 }], drop: 'thorn' },
  { n: 9,  label: '暗影突袭',   team: [{ u: 16, c: 1, star: 1 }, { u: 17, c: 3 }, { u: 18, c: 4, star: 1 }, { u: 19, c: 5 }, { u: 8, c: 7 }], drop: 'ward' },
  { n: 10, label: '雷霆战阵',   team: [{ u: 12, c: 0, star: 1 }, { u: 13, c: 2, star: 1 }, { u: 14, c: 4, star: 2 }, { u: 15, c: 6 }, { u: 10, c: 8, star: 1 }], drop: 'blood' },
  { n: 11, label: '群星陨落',   team: [{ u: 0, c: 0, star: 2 }, { u: 4, c: 2, star: 2 }, { u: 8, c: 4, star: 2 }, { u: 12, c: 6, star: 1 }, { u: 16, c: 8, star: 1 }], drop: 'gem' },
  { n: 12, label: 'BOSS · 星陨巨像', team: [{ u: 20, c: 4, star: 2 }, { u: 2, c: 1, star: 1 }, { u: 6, c: 3, star: 1 }, { u: 10, c: 5, star: 1 }, { u: 14, c: 7, star: 1 }], drop: 'ward' },
];

if (typeof module !== 'undefined' && module.exports) {
  module.exports = {
    FIRE, WATER, WIND, THUNDER, DARK, NONE, ROSTER, DUMMY, BOSS, getUnit, BOND_TIERS, FACTION_MECH,
    FACTION_NAME, ROLE_NAME, MECH_PARAMS, ADJ, isAdj, computeBonds, mulberry32, simulate, battleStats,
    PRESETS, STAR_MULT, ITEMS, ECONOMY, WAVES, costOf, rollShop, computeIncome,
    buildSide, act, endRound, dealDamage, effAtk, pickTarget, pickBasicTarget,
  };
}

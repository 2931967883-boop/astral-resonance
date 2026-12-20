const E = require('./engine.js');

/* ---- 1. 引擎完整性 + 新旧矩阵 ---- */
console.log('=== 旧矩阵复验（3000 局） ===');
const rows = [['balance', 'balance'], ['firecore', 'balance'], ['windcore', 'balance'], ['firecore', 'watercore']];
for (const [a, b] of rows) {
  const s = E.battleStats(E.PRESETS[a].team, E.PRESETS[b].team, 3000);
  console.log(`${a} vs ${b}: ${(s.winRate * 100).toFixed(1)}% r=${s.avgRounds.toFixed(1)}`);
}
console.log('=== 新阵营 ===');
for (const [a, b] of [['thundercore', 'balance'], ['darkcore', 'balance'], ['thundercore', 'darkcore']]) {
  const s = E.battleStats(E.PRESETS[a].team, E.PRESETS[b].team, 3000);
  console.log(`${a} vs ${b}: ${(s.winRate * 100).toFixed(1)}% r=${s.avgRounds.toFixed(1)}`);
}

/* ---- 2. 升星与装备 ---- */
const r1 = E.simulate([{ u: 0, c: 4, star: 2, item: 'sword' }], [{ u: 5, c: 4, star: 1, item: 'armor' }], 1);
console.log('2星烬刃(剑) vs 1星汐雨(甲):', r1.winner, 'rounds', r1.rounds);

/* ---- 3. 冒险 bot ---- */
function botRun(seed) {
  const rng = E.mulberry32(seed);
  let gold = E.ECONOMY.startGold, hp = E.ECONOMY.startHp, level = 1, exp = 0, streak = 0;
  const bench = E.ECONOMY.startUnits.map(u => ({ u, star: 0 }));
  const board = {};
  const items = [];
  let lastWon = false;

  function roles() { return new Set([...bench, ...Object.values(board)].map(b => E.getUnit(b.u).role)); }
  function supCount() {
    return bench.filter(b => E.getUnit(b.u).role === 'sup').length +
      Object.values(board).filter(b => E.getUnit(b.u).role === 'sup').length;
  }
  function placeAll() {
    const cap = E.ECONOMY.boardCap[level - 1];
    const cnt = {};
    bench.forEach(b => { const f = E.getUnit(b.u).faction; cnt[f] = (cnt[f] || 0) + 1; });
    let major = 'fire', best = -1;
    for (const f in cnt) if (cnt[f] > best) { best = cnt[f]; major = f; }
    bench.sort((x, y) =>
      (E.getUnit(y.u).role === 'tank' ? 1 : 0) - (E.getUnit(x.u).role === 'tank' ? 1 : 0) ||
      (E.getUnit(x.u).faction === major ? 0 : 1) - (E.getUnit(y.u).faction === major ? 0 : 1));
    const cells = [4, 1, 3, 5, 7, 0, 2, 6, 8];
    for (let i = 0; i < cells.length && Object.keys(board).length < cap; i++) {
      const c = cells[i];
      if (board[c]) continue;
      const b = bench.shift();
      if (!b) break;
      board[c] = b;
    }
  }
  function combine() {
    const groups = {};
    bench.forEach(b => (groups[b.u] = groups[b.u] || []).push({ ref: b }));
    for (const c in board) (groups[board[c].u] = groups[board[c].u] || []).push({ ref: board[c], cell: +c });
    const newBench = [];
    for (const u in groups) {
      const arr = groups[u];
      arr.sort((a, b) => (b.ref.star || 0) - (a.ref.star || 0));
      while (arr.length >= 3) {
        const keep = arr.shift(), e1 = arr.shift(), e2 = arr.shift();
        for (const e of [keep, e1, e2]) if (e.cell !== undefined) delete board[e.cell];
        newBench.push({ u: +u, star: (keep.ref.star || 0) + 1, item: keep.ref.item || e1.ref.item || e2.ref.item });
      }
      for (const e of arr) if (e.cell === undefined) newBench.push(e.ref);
    }
    bench.length = 0;
    bench.push(...newBench);
  }
  function buyFrom(shop, FLOOR, early) {
    const boardCount = Object.keys(board).length;
    let bought = 0;
    for (const u of shop) {
      const cost = E.costOf(u);
      const def = E.getUnit(u);
      const rs = roles();
      const needTank = !rs.has('tank');
      const needSup = !rs.has('sup');
      if (def.role === 'sup' && supCount() >= 2 && !needSup) continue;
      const affordable = early ? gold >= cost :
        (gold - cost >= FLOOR || (needTank && def.role === 'tank') || (needSup && def.role === 'sup'));
      if (affordable && bench.length + boardCount < 12) {
        gold -= cost;
        bench.push({ u, star: 0 });
        bought++;
      }
    }
    return bought;
  }

  const log = [];
  for (let w = 0; w < E.WAVES.length; w++) {
    gold += E.computeIncome(gold, streak, lastWon);
    const cap = E.ECONOMY.boardCap[level - 1];
    const early = bench.length + Object.keys(board).length < cap + 2;
    const bought = buyFrom(E.rollShop(level, rng), 8, early);
    if (bought === 0 && gold >= E.ECONOMY.refreshCost + 10) {
      gold -= E.ECONOMY.refreshCost;
      buyFrom(E.rollShop(level, rng), 8, early);
    }
    if (level < 5 && exp < E.ECONOMY.levelExp[level] && gold >= E.ECONOMY.expCost + 8 &&
        bench.length + Object.keys(board).length >= cap) {
      gold -= E.ECONOMY.expCost;
      exp += E.ECONOMY.expPerBuy;
      if (exp >= E.ECONOMY.levelExp[level]) level++;
    }
    combine();
    placeAll();
    const team = Object.entries(board).map(([c, b]) => ({ u: b.u, c: +c, star: b.star || 0, item: b.item }));
    const r = E.simulate(team, E.WAVES[w].team, seed * 1000 + w);
    lastWon = r.winner === 'A';
    if (lastWon) { streak++; if (E.WAVES[w].drop) items.push(E.WAVES[w].drop); }
    else { streak = 0; hp -= 3 + E.WAVES[w].n; }
    if (items.length) {
      for (const c in board) {
        if (!board[c].item && items.length) board[c].item = items.shift();
      }
    }
    log.push({ wave: E.WAVES[w].n, won: lastWon, hp, gold: Math.floor(gold), level, units: Object.keys(board).length, streak });
    if (hp <= 0) break;
  }
  return log;
}

console.log('=== 冒险 bot（60 种子） ===');
const N = 60;
const waveWin = new Array(12).fill(0);
const waveTotal = new Array(12).fill(0);
const cleared = [];
for (let s = 0; s < N; s++) {
  const log = botRun(100 + s);
  let lastWon = 0;
  log.forEach(e => { waveWin[e.wave - 1] += e.won ? 1 : 0; waveTotal[e.wave - 1]++; lastWon = e.won ? e.wave : lastWon; });
  cleared.push(lastWon);
}
for (let i = 0; i < 12; i++) {
  console.log(`波${String(i + 1).padStart(2)} 胜率=${(waveWin[i] / Math.max(1, waveTotal[i]) * 100).toFixed(0)}%`);
}
const avgCleared = cleared.reduce((a, b) => a + b, 0) / N;
console.log('平均通过波数:', avgCleared.toFixed(1), '/ 12, 通关率:', (cleared.filter(c => c === 12).length / N * 100).toFixed(0) + '%');
console.log('bot 首局日志:', JSON.stringify(botRun(100)));

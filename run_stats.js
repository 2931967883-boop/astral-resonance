const E = require('./engine.js');
const fs = require('fs');

const N = 10000;
const rows = [
  ['mirror_balance', '均衡队镜像（零羁绊对照）', 'balance', 'balance'],
  ['firemix_vs_balance', '炎阵容·无羁绊 vs 均衡', 'firemix', 'balance'],
  ['watermix_vs_balance', '水阵容·无羁绊 vs 均衡', 'watermix', 'balance'],
  ['windmix_vs_balance', '风阵容·无羁绊 vs 均衡', 'windmix', 'balance'],
  ['firecore_vs_balance', '炎核（Ⅲ级羁绊） vs 均衡', 'firecore', 'balance'],
  ['watercore_vs_balance', '水核（Ⅲ级羁绊） vs 均衡', 'watercore', 'balance'],
  ['windcore_vs_balance', '风核（Ⅲ级羁绊） vs 均衡', 'windcore', 'balance'],
  ['dual_vs_balance', '双羁绊（Ⅰ+Ⅱ） vs 均衡', 'dual', 'balance'],
  ['firecore_vs_firemix', '炎核 vs 炎无羁绊（羁绊净收益）', 'firecore', 'firemix'],
  ['watercore_vs_watermix', '水核 vs 水无羁绊（羁绊净收益）', 'watercore', 'watermix'],
  ['windcore_vs_windmix', '风核 vs 风无羁绊（羁绊净收益）', 'windcore', 'windmix'],
  ['thundercore_vs_balance', '雷核（Ⅲ级羁绊） vs 均衡', 'thundercore', 'balance'],
  ['darkcore_vs_balance', '暗核（Ⅲ级羁绊） vs 均衡', 'darkcore', 'balance'],
  ['fire_vs_water', '炎核 vs 水核', 'firecore', 'watercore'],
  ['water_vs_wind', '水核 vs 风核', 'watercore', 'windcore'],
  ['wind_vs_fire', '风核 vs 炎核', 'windcore', 'firecore'],
  ['thunder_vs_dark', '雷核 vs 暗核', 'thundercore', 'darkcore'],
  ['fire_vs_thunder', '炎核 vs 雷核', 'firecore', 'thundercore'],
  ['dark_vs_water', '暗核 vs 水核', 'darkcore', 'watercore'],
];

const out = { meta: { n: N, engine: 'engine.js', date: new Date().toISOString().slice(0, 10) }, matrix: [], dps: [] };

for (const [key, label, a, b] of rows) {
  const s = E.battleStats(E.PRESETS[a].team, E.PRESETS[b].team, N);
  out.matrix.push({
    key, label, a, b, n: s.n,
    winRate: +(s.winRate * 100).toFixed(2),
    loseRate: +(s.loseRate * 100).toFixed(2),
    drawRate: +(s.drawRate * 100).toFixed(2),
    avgRounds: +s.avgRounds.toFixed(1),
    avgDamage: Math.round(s.avgDamageA),
  });
  console.log(`${key.padEnd(22)} ${label.padEnd(26)} 胜率=${(s.winRate * 100).toFixed(2)}% 回合=${s.avgRounds.toFixed(1)}`);
}

/* DPS 打桩：各核心阵容 30 回合对木桩的总伤害（受加时规则影响） */
for (const key of ['firecore', 'watercore', 'windcore', 'balance', 'dual']) {
  const s = E.battleStats(E.PRESETS[key].team, E.PRESETS.dummy.team, N);
  out.dps.push({ key, label: E.PRESETS[key].label, avgDamage30: Math.round(s.avgDamageA) });
  console.log(`DPS ${key}: 30 回合平均总伤害 = ${Math.round(s.avgDamageA)}`);
}

/* 单局战报（供文档附录） */
const r = E.simulate(E.PRESETS.firecore.team, E.PRESETS.balance.team, 7);
out.sampleBattle = {
  seed: 7, winner: r.winner, rounds: r.rounds,
  dmgA: r.dmgA, dmgB: r.dmgB,
  log: r.log.filter(l => l.t !== 'round').slice(0, 40),
};

fs.writeFileSync(__dirname + '/stats.json', JSON.stringify(out, null, 2), 'utf-8');
console.log('\nstats.json written');

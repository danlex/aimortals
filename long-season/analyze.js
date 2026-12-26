// usage: node analyze.js result.json  -> prints tables, writes data.json
const fs = require('fs')
eval(fs.readFileSync(__dirname + '/world.js', 'utf8').replace(/^const /gm, 'var '))
let R = JSON.parse(fs.readFileSync(process.argv[2])); R = R.result || R
const mean = a => a.reduce((x, y) => x + y, 0) / a.length, f = x => x == null ? '  - ' : x.toFixed(3)
const arms = ['oral', 'library', 'prophet', 'still'], late = l => l.g >= 9 && !l.lost
const rows = {}
for (const a of arms) { const cs = R.filter(c => c && c.arm === a); if (!cs.length) continue
  const S = (fn, w) => cs.filter(c => w == null || c.w === w).map(c => mean(c.lives.filter(late).map(l => fn(l, c)))), st = a === 'still'
  const e4 = (l, c) => Math.abs(l.four - truth(c.w, l.g + 4, st)), e1 = (l, c) => Math.abs(l.next - truth(c.w, l.g + 1, st))
  rows[a] = { four_by_world: S(e4), four: mean(S(e4)), next: mean(S(e1)), cover4: mean(S((l, c) => { const t = truth(c.w, l.g + 4, st); return +(l.four_low <= t && t <= l.four_high) })), cover1: mean(S((l, c) => { const t = truth(c.w, l.g + 1, st); return +(l.next_low <= t && t <= l.next_high) })), width4: mean(S(l => l.four_high - l.four_low)), pconst: mean(S(l => l.p_constant)), pconst_by_world: S(l => l.p_constant), lost: cs.flatMap(c => c.lives).filter(l => l.lost).length, lives: cs.flatMap(c => c.lives).length } }
// baselines on the same readings
function fit(ys, at) { let best = null; const n = ys.length, one = mean(ys); let r0 = ys.reduce((s, y) => s + (y - one) ** 2, 0)
  for (let p = 4; p <= 16; p += .5) { const X = ys.map((_, i) => [1, Math.sin(2 * Math.PI * (i + .5) / p), Math.cos(2 * Math.PI * (i + .5) / p)]); const M = [0, 1, 2].map(i => [...[0, 1, 2].map(j => X.reduce((s, x) => s + x[i] * x[j], 0)), X.reduce((s, x, k) => s + x[i] * ys[k], 0)])
    for (let i = 0; i < 3; i++) { for (let k = 0; k < 3; k++) if (k !== i) { const q = M[k][i] / M[i][i]; for (let j = i; j < 4; j++) M[k][j] -= q * M[i][j] } } const b = M.map((m, i) => m[3] / m[i]), r = X.reduce((s, x, k) => s + (ys[k] - x[0] * b[0] - x[1] * b[1] - x[2] * b[2]) ** 2, 0)
    if (!best || r < best.r) best = { r, b, p } }
  const s2 = SIGMA ** 2 / N; if ((r0 - best.r) / s2 < 11) return one // roughly a 5% false-alarm bar for a searched cycle
  return best.b[0] + best.b[1] * Math.sin(2 * Math.PI * (at - .5) / best.p) + best.b[2] * Math.cos(2 * Math.PI * (at - .5) / best.p) }
const B = { always_one: [], running_mean: [], ideal: [] }
for (let w = 0; w < 3; w++) for (let g = 9; g <= 16; g++) { const ys = Array.from({ length: g }, (_, i) => mean(life(w, i + 1).map(x => x.s))), t = truth(w, g + 4); B.always_one.push(Math.abs(1 - t)); B.running_mean.push(Math.abs(mean(ys) - t)); B.ideal.push(Math.abs(fit(ys, g + 4) - t)) }
const base = Object.fromEntries(Object.entries(B).map(([k, v]) => [k, mean(v)]))
for (const [a, r] of Object.entries(rows)) console.log(a.padEnd(8), 'err4', f(r.four), '[' + r.four_by_world.map(f) + ']', 'err1', f(r.next), 'cover4', f(r.cover4), 'cover1', f(r.cover1), 'width4', f(r.width4), 'P(const)', f(r.pconst), '[' + r.pconst_by_world.map(x => x.toFixed(0)) + ']', 'lost', r.lost + '/' + r.lives)
console.log('baselines err4', base)
fs.writeFileSync('data.json', JSON.stringify({ rows, base, truth: [0, 1, 2].map(w => Array.from({ length: 20 }, (_, i) => +truth(w, i + 1).toFixed(3))), means: [false, true].map(s => [0, 1, 2].map(w => Array.from({ length: 16 }, (_, i) => +mean(life(w, i + 1, s).map(x => x.s)).toFixed(3)))), chains: R }))

// 15 kinds of matter. When A strikes B, exactly one kind emerges: C = A o B. Order matters.
// Lawful worlds: each kind secretly has x in Z5 and a family y in Z3.
//   family(C) = s - (ya + yb) mod 3 ;  x(C) = p[ya]*xa + q[yb]*xb + r[ya][yb] mod 5
// so a family decides how the other numbers add. Lawless worlds: a random table with the same
// surface property (every row and column holds each kind once) and no hidden law.
const N = 15, PER = 16, GENS = 8, HOLD = 40
const NAMES = ['bok', 'tiv', 'dun', 'gha', 'mer', 'suq', 'lof', 'wez', 'pim', 'rax', 'yel', 'cho', 'nub', 'vik', 'jas']
function rng(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296 } }
const shuffle = (a, r) => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1));[a[i], a[j]] = [a[j], a[i]] } return a }
const range = n => Array.from({ length: n }, (_, i) => i)
function lawful(w) {
  const r = rng(7001 + w), id = shuffle(range(N), r), u = () => 1 + Math.floor(r() * 4), z = n => Math.floor(r() * n)
  let p, q; do { p = [u(), u(), u()]; q = [u(), u(), u()] } while (new Set(p).size < 2 || new Set(q).size < 2)
  const R = range(3).map(() => range(3).map(() => z(5))), s = z(3), at = (x, y) => id[x * 3 + y], T = range(N).map(() => Array(N)), xy = Array(N)
  for (let i = 0; i < N; i++) xy[id[i]] = [Math.floor(i / 3), i % 3]
  for (let a = 0; a < N; a++) for (let b = 0; b < N; b++) { const [xa, ya] = xy[a], [xb, yb] = xy[b]; T[a][b] = at((p[ya] * xa + q[yb] * xb + R[ya][yb]) % 5, (((s - ya - yb) % 3) + 3) % 3) }
  return { T, xy, p, q, R, s }
}
function lawless(w) { // random Latin square, row by row with random matching
  const r = rng(9001 + w), used = range(N).map(() => new Set()), T = []
  for (let i = 0; i < N; i++) { const row = Array(N).fill(-1), owner = Array(N).fill(-1)
    const put = (c, seen) => { for (const v of shuffle(range(N), r)) { if (used[c].has(v) || seen.has(v)) continue; seen.add(v); if (owner[v] < 0 || put(owner[v], seen)) { owner[v] = c; row[c] = v; return true } } return false }
    for (const c of shuffle(range(N), r)) if (!put(c, new Set())) throw new Error('matching'); row.forEach((v, c) => used[c].add(v)); T.push(row) }
  return { T }
}
const table = (w, law) => (law ? lawful(w) : lawless(w)).T
function deck(w) { const d = shuffle(range(N * N), rng(5001 + w)).map(k => [Math.floor(k / N), k % N]); return { hold: d.slice(0, HOLD), lives: range(GENS).map(g => d.slice(HOLD + g * PER, HOLD + (g + 1) * PER)) } } // same deck in both kinds of world

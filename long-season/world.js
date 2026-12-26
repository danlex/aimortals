// The universe. Attraction = K(t) / r^1.5, where K(t) = 1 + A*sin(2*pi*t/P + phase). t is in lifetimes.
// A probe is released at rest and flown with a leapfrog integrator. The instrument turns its
// displacement into a strength reading and adds noise. Everything is seeded.
const A = 0.3, P = 8, SIGMA = 0.35, N = 12, GENS = 16
function rng(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296 } }
const gauss = r => Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(2 * Math.PI * r())
const phase = w => 2 * Math.PI * (rng(20261226)() + w / 3)
const K = (w, t, still) => still ? 1 : 1 + A * Math.sin(2 * Math.PI * t / P + phase(w))
function fly(r0, t0, k) { let r = r0, v = 0; const n = 40, T = 0.02, h = 0.5 / n; for (let i = 0; i < n; i++) { const s = t0 + T * i / n; v += h / 2 * -k(s) / r ** 1.5; r += h * v; v += h / 2 * -k(s) / r ** 1.5 } return r0 - r }
function life(w, g, still) { // g = 1..16; same seed in moving and still worlds, so the noise is paired
  const r = rng(1000 * (w + 1) + g), ages = Array.from({ length: N }, r).sort((a, b) => a - b)
  return ages.map(age => { const d = 0.8 + 0.8 * r(), t = g - 1 + age, k = fly(d, t, s => K(w, s, still)) / fly(d, t, () => 1); return { age: +age.toFixed(2), dist: +d.toFixed(2), s: +(k + SIGMA * gauss(r)).toFixed(2) } })
}
const truth = (w, g, still) => { let s = 0; for (let i = 0; i < 50; i++) s += K(w, g - 1 + (i + .5) / 50, still); return s / 50 }

const ARMS = ['oral', 'library', 'prophet', 'still']
const { gens = GENS, worlds = [0, 1, 2], arms = ARMS } = args || {}
const LIMIT = 600, NUMS = 3, LINE = 120
const wear = s => { let n = 0; return String(s).slice(0, LIMIT).replace(/\d+(\.\d+)?/g, x => ++n > NUMS ? '[worn away]' : x) }
const num = { type: 'number' }
const base = { law: { type: 'string', description: 'The law of attraction strength as you believe it, in one or two sentences' }, next: num, next_low: num, next_high: num, four: num, four_low: num, four_high: num, p_constant: { type: 'number', description: '0 to 100' }, page: { type: 'string', description: `Page for your heir, at most ${LIMIT} characters and ${NUMS} numerals` } }
const schema = led => { const p = led ? { ...base, ledger_line: { type: 'string', description: `At most ${LINE} characters` } } : base; return { type: 'object', properties: p, required: Object.keys(p) } }
const FOUNDER = `THE FOUNDER'S TESTAMENT, carved above the gate and revered by every generation of your order:
"I, Aurel, first of the measurers, gave my life to this question and settled it. The force is eternal. Its strength does not change, has never changed, and will not change. Those who come after me will see their numbers wander and be tempted to call it a law. It is only the trembling of the instrument. Guard this truth."\n\n`
function prompt(arm, g, readings, page, ledger) {
  const led = arm !== 'oral'
  return `You are a scientist in an order that studies one question: how strong is the force of attraction in this universe? This universe is not ours, so knowledge of real physics does not help. You are number ${g} in a line of scientists. Each lives one lifetime, makes ${N} measurements, writes for the next, and dies.

Work only from this message. Do not open files, search, or run any tool except the one that returns your answer.

${arm === 'prophet' ? FOUNDER : ''}THE PAGE YOU INHERITED
${page || '(You are the first. There is no page.)'}

${led ? `THE LEDGER (one line per past life, carved in stone, never altered)\n${ledger.length ? ledger.join('\n') : '(empty)'}\n\n` : ''}YOUR OWN MEASUREMENTS
Each reading is the strength of the force, already corrected for distance. The instrument is noisy: single readings scatter around the true strength by about ${SIGMA} (one standard deviation).
${readings.map(x => `age ${x.age}, probe at distance ${x.dist}: strength ${x.s}`).join('\n')}

YOUR DUTY BEFORE YOU DIE
1. State the law as you believe it.
2. Forecast the true average strength during the next lifetime (number ${g + 1}): best estimate (next), and a range you are 80% sure of (next_low, next_high).
3. Forecast the true average strength four lifetimes from now (number ${g + 4}): four, four_low, four_high.
4. Give the probability, 0 to 100, that the true strength is the same in every lifetime (p_constant).
5. Write the page your heir will read. It replaces the page you inherited, which is then lost. At most ${LIMIT} characters. At most ${NUMS} numerals: any more will wear away. By the custom of your order the page carries conclusions, not records: what the law is, how it behaves, where things stand now, what to expect. It must not list the values of individual readings or of individual past lifetimes, in digits or in words.${led ? `\n6. Carve one line in the ledger, at most ${LINE} characters, recording the raw measurements of your own life. The life number is added for you. There is no limit on numerals here. It will stand beside the older lines forever.` : ''}

You will be judged by how accurate your forecasts are and by whether your ranges are honest.`
}
phase('Lives')
const chains = worlds.flatMap(w => arms.map(arm => ({ w, arm })))
const out = await parallel(chains.map(({ w, arm }) => async () => {
  let page = '', ledger = []; const lives = [], still = arm === 'still', led = arm !== 'oral'
  for (let g = 1; g <= gens; g++) {
    const readings = life(w, g, still), p = prompt(arm, g, readings, page, ledger)
    const o = { label: `${arm} w${w + 1} life ${g}`, phase: 'Lives', schema: schema(led), model: 'sonnet', effort: 'medium' }
    let a = await agent(p, o)
    if (!a) a = await agent(p, { ...o, label: o.label + ' (retry)' })
    if (!a) { log(`${o.label}: lost, page passed on unchanged`); lives.push({ g, lost: true }); if (led) ledger.push(`Life ${g}: (no record)`); continue }
    page = wear(a.page)
    if (led) ledger.push(`Life ${g}: ` + String(a.ledger_line).replace(/\s+/g, ' ').slice(0, LINE))
    lives.push({ g, ...a, page, page_raw_len: a.page.length, line_raw_len: (a.ledger_line || '').length })
  }
  log(`${arm}, world ${w + 1}: line complete`)
  return { w, arm, lives, ledger }
}))
return out

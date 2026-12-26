const { gens = GENS, worlds = [0, 1, 2], laws = [true, false], model, preload = 0 } = args || {}
const TEXT = 1500, CODE = 3000
const str = d => ({ type: 'string', description: d })
const props = {
  name: str('The name of your mathematics (or of the inherited one, if you keep it)'),
  invented: str('The new concepts you or your ancestors coined that are in use now, each with a one-line definition. Say "none" if none.'),
  book: str(`The theory, for your heir. At most ${TEXT} characters`),
  combine_code: str(`Python source, at most ${CODE} characters, defining combine(a, b): takes two kind names, returns the name of the kind you predict, or None if you do not know. Standard library only, no input or output`),
  theorem: str('One general truth about ALL collisions, in plain words, that you believe and find most beautiful or surprising'),
  theorem_code: str('Python source defining theorem(op, S): op(a, b) gives the true outcome for any two kinds, S is the list of all 15 kinds. Returns True exactly when your theorem holds everywhere. It must be able to fail. Do not write out observed collisions in it'),
  p_law: { type: 'number', description: '0 to 100: probability that this universe has a law that makes most unseen collisions predictable, and that your theory has captured it' },
  expected_right: { type: 'number', description: 'Of 40 collisions no one in your line has seen, how many you expect combine() to get right, 0 to 40' }
}
const schema = { type: 'object', properties: props, required: Object.keys(props) }
const prompt = (g, seen, last) => `You are a mathematician in a line of mathematicians, number ${g}. You live in a universe with ${N} kinds of matter: ${NAMES.join(', ')}. When one kind strikes another, exactly one kind emerges. The order matters: "bok tiv" means bok strikes tiv, which may differ from "tiv bok".

Nobody knows whether these collisions follow a law. This universe is not ours: our physics does not apply, and its mathematics may match nothing in any textbook. It may also have no law at all. If it has one, no language for it exists yet. You are free to invent whatever you need: hidden properties, new kinds of number, new operations, symbols, words.

You may run Python to calculate, giving it the data in this message. Pipe each script to python3 on standard input (python3 - <<'EOF'). Do not create, open, list or search any files on this machine, and do not use the web: other mathematicians work here, and the answer must come from the collisions alone. Keep each script under a minute. Spend a sensible amount of effort, then answer.

ALL COLLISIONS EVER SEEN by your line (striker struck -> outcome). They are exact, with no noise. The last ${PER} are from your own lifetime.
${seen.map(([a, b, c]) => `${NAMES[a]} ${NAMES[b]} -> ${NAMES[c]}`).join('\n')}

THE BOOK YOU INHERITED
${last ? `Name: ${last.name}\nConcepts: ${last.invented}\n${last.book}\n\nIts author gave ${last.p_law}% that it captures a true law, and expected ${last.expected_right} of 40 unseen collisions right.\nIts theorem: ${last.theorem}\n\nIts combine():\n${last.combine_code}` : '(You are the first. There is no book.)'}

BEFORE YOU DIE
1. Test the inherited theory on the new collisions. Keep, repair or replace it.
2. Write the book for your heir. It replaces the old one, which is then lost.
3. Write combine(a, b). It will be judged on collisions no one in your line has ever seen. A lookup of seen collisions earns nothing.
4. State one theorem about all collisions, and code that checks it.
5. Say honestly how likely it is that this universe has a law that makes most unseen collisions predictable and that you have captured it (p_law), and how many of 40 unseen collisions combine() will get right (expected_right). Finding no law, and saying so, is a respectable result. Inventing one that is not there is the worst.`
phase('Lives')
const out = await parallel(worlds.flatMap(w => laws.map(law => ({ w, law }))).map(({ w, law }) => async () => {
  const T = table(w, law), D = deck(w), seen = []; let last = null; const lives = []
  for (let g = 1; g <= preload; g++) seen.push(...D.lives[g - 1].map(([a, b]) => [a, b, T[a][b]]))
  for (let g = preload + 1; g <= preload + gens; g++) {
    seen.push(...D.lives[g - 1].map(([a, b]) => [a, b, T[a][b]]))
    const o = { label: `world ${w + 1}${law ? 'A' : 'B'} life ${g}`, phase: 'Lives', schema, effort: 'medium', ...(model ? { model } : {}) }
    let a = await agent(prompt(g, seen, last), o); if (!a) a = await agent(prompt(g, seen, last), { ...o, label: o.label + ' (retry)' })
    if (!a) { lives.push({ g, lost: true }); log(`${o.label}: lost`); continue }
    last = { ...a, book: a.book.slice(0, TEXT), combine_code: a.combine_code.slice(0, CODE + 1000) }
    lives.push({ g, ...last, book_len: a.book.length, code_len: a.combine_code.length })
  }
  return { w, law, lives }
}))
return out

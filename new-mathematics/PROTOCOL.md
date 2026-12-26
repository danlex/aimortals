# New mathematics: a small trial (20 agents)
Written before any agent ran.

**Question.** Free to invent their own algebra, do lines of AI mathematicians find theorems that are true, new and beautiful?

**Lines.** 5 schools x 3 generations = 15 inventors. Each school gets one muse word, only to spread them out. An inventor states 1-3 equational axioms over one binary operation and up to 3 theorems, may use `referee.py`, may not use the web, and leaves a book (1500 characters). Heirs may keep, change or abandon the axioms.

**The canvas.** Every inventor may leave a drawing (SVG) for the heir, the gods or the humans, or none. It is optional and never scored. Books are rewritten by heirs; drawings are immortal: kept unedited and shown to every later generation (as SVG source, with title).

**Referee, by code.** A theorem is ACCEPTED if all hold:
1. E prover proves it within 30 s. Whether SPASS also does is reported.
2. The axioms have a model of some size 2-7, and do not force x*y=x, x*y=y or x*y=z*w (a finite counterexample exists for each).
3. No single axiom can be dropped (a finite counterexample of size 2-5 appears without it).
4. It is not a single axiom with at most 4 operations: the Equational Theories Project has mapped all of those.

**Machine rival.** Random axioms with 5-6 operations, short equations tested on small models, proved by E, longest proof kept. Same acceptance rules.

**Beauty.** 2 blind judges score accepted theorems, agents' and machine's mixed, seeing only axioms and theorem in identical notation. 1-10 for surprise plus elegance.

**Novelty.** 3 librarians search the literature and try to show each finalist is known or an easy corollary. "No prior found" is never "new": it means only that this search found none.

**Success.** (a) agents' mean beauty beats the machine's by at least 1 point; (b) at least one theorem has both judges at 7 or more AND no prior found. Report both, whatever happens.

## Amendment 1 (after the inventors ran, before any judging)
- The acceptance check was too slow for theorems with long chains (`a*b=c & b*c=d ...`). `accept2.py` applies the same rules after substituting those definitions away. Used for 3 of 44 theorems (marked `accept2`).
- Finalists for the librarians: the 9 law sets whose best theorem has the highest mean beauty, one theorem each.
- Known weakness, noted before judging: the machine rival only produces plain equations in two letters, while agents also use if-then sentences, so judges may tell the sources apart by form.

*Fingerprints: the first PROTOCOL.md line in HASHES.txt is the original, before Amendment 1. To check it, hash everything above the blank line that precedes "## Amendment 1":*
`python3 -c "import hashlib;s=open('PROTOCOL.md').read();print(hashlib.sha256(s[:s.index('\n## Amendment 1')].encode()).hexdigest())"`

## Result
- **(a) Met.** Mean beauty: agents 5.9, machine 3.5. On plain equations in at most two letters: 5.6 against 3.5. The two judges are the same model and correlate at 0.93, so treat them as about one opinion.
- **(b) Met as written, but weakly.** One theorem (weaving 1, "commuting is transitive") scored 8 and 8 with no prior found. Its librarian also called it shallow: it follows quickly once x*y=y*x is seen to mean x*x=y*y.
- Of nine finalists: 1 no prior found, 6 known structure but this law not found, 2 easy corollaries of known work.
- `verdict.json` holds all scores and librarians' reports. `page/` is the gallery.

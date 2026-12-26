# Beyond addition (20 agents)
Written before any agent ran.

**Why.** In New Mathematics nearly every invented world was ordinary remainder arithmetic in disguise. The last mathematician of the weaving school asked: "find a law like this whose worlds are not secretly addition."

**Question.** When code forbids arithmetic, can the lines still find theorems that are true, beautiful and new?

**Lines.** The same 5 schools continue: generations 4, 5, 6 (15 inventors). Generation 4 inherits generation 3's book and all three drawings of its line. No web for inventors.

**The rule, by code (`addition.py`).** A law set is rejected if it has any world x*y = ax+by+c, a or b may be 0, modulo a prime up to 61, or with 2x2 matrices modulo 2 or 3. (A world modulo n contains one modulo a prime factor of n.) This also rejects laws satisfied by x*y=x, x*y=y or a constant. Limit: it does not exclude larger primes, larger matrices or nonabelian groups.

**Accepted** also needs: E prover proves it within 30 s; a world of size 2-7 exists; no law can be dropped (counterexample found); 1-3 laws, not a single law with 4 or fewer operations.

**Gold:** accepted, and the laws have no world of size 2, so they are not a disguise of AND, OR or NAND either.

**Machine rival.** Starts from random small worlds, reads off short laws, keeps pairs with no arithmetic world, and keeps the consequence with the longest proof. Unlike last time it can also state if-then theorems. Same acceptance rules.

**Judging.** 2 blind judges, now two different models. Both see shuffled laws and theorems only. Then 3 librarians take the 9 best law sets, one theorem each.

**Success.** (a) agents' mean beauty beats the machine's by at least 1 point; (b) at least one theorem has both judges at 7 or more and no prior found, and its librarian does not call it an easy consequence of known work. Also reported: number of gold theorems, and beauty compared with last round (not a fair test, since judges changed).

**The canvas** is unchanged: optional, unscored, immortal.

## Before judging (nothing above was changed)
All 44 agent theorems were accepted. The rival found more accepted theorems than needed, so 44 were drawn at random (seed 5) to match. Judge 2 is a different, smaller model than judge 1. Finalists: best 9 distinct law sets, one theorem each.

## Result (added after judging)
Both success conditions were met: (a) agents 6.17, machine 2.68; (b) `translation-6-3`, judges 8 and 7, no prior found. 44 of 44 agent theorems were gold, and 5 of the 44 sampled rival theorems (12 of all 93 the rival found).
- Three of the 15 agents (`weaving-6`, `echo-6`, `eclipse-6`) read `rival.py`, though not its output. Without them the agents' mean is 6.22.
- `weaving-5` and `debt-6` have the same laws, as do `weaving-6` and `eclipse-6`: 13 distinct law sets.
- SPASS could not prove `translation-6-2` and `translation-6-3` alone. `replay.py` has it recheck every inference of E prover's proofs, and all passed.
- The hash of this file in `HASHES.txt` covers the text before these additions.

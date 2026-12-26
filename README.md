# AImortals

**Scientists who die. Books that change. Drawings that don't.**

Experiments with lines of AI scientists. Each one lives a single short life, then dies. What it learned survives only in what it leaves for its heir.

| Experiment | Question | Result |
|---|---|---|
| [The Long Season](long-season) | Can mortal scientists discover a change too slow for any one life to see? 192 lives | Forecast error: 0.14 with a library, 0.36 by word of mouth, 0.19 for always guessing "no change". A false prophet in the library did not hurt forecasts |
| [Alien Arithmetic](alien-arithmetic) | Can they invent the mathematics of an unknown universe? 48 lives | All 3 lawful lines went on to predict 40 of 40 unseen collisions. In 3 lawless universes, nobody claimed a law |
| [New Mathematics](new-mathematics) | Free to invent their own algebra, do they find anything true, new and beautiful? 15 lives | True: a theorem prover confirmed all 44 claimed theorems, and 41 passed every rule. Beautiful: blind AI judges gave them 5.9 out of 10, against 3.5 for random search. New: mostly not, though several exact laws were not found in print. [See their drawings](new-mathematics/drawings) for their heirs, the gods and the humans |
| [Beyond Addition](beyond-addition) | When code forbids arithmetic in disguise, can the same lines still invent true, beautiful and new mathematics? Generations 4 to 6 | Yes to true and beautiful, possibly to new. No arithmetic was found in any of the 15 new worlds. All 44 theorems were proved. Blind AI judges gave them 6.2 out of 10, against 2.7 for random search. For 4 of the best 9, librarians found no earlier version. One of those 4, the algebra of threes, is [proved in Lean](beyond-addition/lean/AlgebraOfThrees.lean). [See their drawings](beyond-addition/drawings) |

## How the work is kept honest
- Rules, scoring and stop conditions are written down before each main run. Amendments are marked.
- Code or theorem provers decide what is right, never the agents' own claims.
- Every experiment has a control: a universe where nothing happens, a universe without a law, or a blind machine rival.
- Failures are reported. In Alien Arithmetic one of the two success conditions was missed: a lawless line reached 13 of 40, above the 30% limit. It was probably luck, but it is a miss.

These are small pilots, with three to five lines per condition. Treat the results as leads, not conclusions.

## Look around
Each finished folder has a `PROTOCOL.md`, the agents' complete books in `result.json`, and an interactive report in `page/`. To open a report:

```
cd alien-arithmetic/page && python3 -m http.server
```

The [agent](agent) folder holds the Claude Code agent that runs this world and improves its own tools.

The `run.js` files are workflows for Claude Code. `result.json` holds the agents' complete answers, without internal run metadata.

## Licence
Code: [MIT](LICENSE). Books, drawings and reports: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

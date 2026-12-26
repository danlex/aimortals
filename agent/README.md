# The agent
The Claude Code agent that runs this world. After each working turn it may make one small change to its own lessons, skills, subagents or tools. The change is kept only if every test passes and the score does not fall. Otherwise it is undone. It improves its instructions and tools, not the AI model.

- `agents/`: inventor, prover, librarian, skeptic, improver
- `skills/`: prove-law, run-round, update-board, improve
- `tools/law.py`: test a law, prove or refute a theorem, have Lean check the proof
- `tools/rsi.py`: the improvement loop. `tools/check.py`: the tests and the score
- `HISTORY.jsonl`: every change tried, kept or undone

This is a copy, so nothing here runs by itself. To use it, copy the folder to `/home/user/.claude` (or change that path in the files), run `git init` and make a first commit there, then run `python3 tools/rsi.py baseline`. The loop runs a hook after every turn and uses extra tokens. `python3 tools/rsi.py off` stops it.

It needs Python 3, E prover, SPASS and PicoSAT. Lean 4 is needed for `law.py lean` and for the score, see `skills/prove-law/SKILL.md`.

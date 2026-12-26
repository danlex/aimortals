---
name: prove-law
description: Check an invented algebraic law and its theorems with two provers, counterexamples, an arithmetic detector and Lean. Use when a law or theorem has to be tested, proved or refuted.
---
Tool: `python3 /home/user/.claude/tools/law.py`

1. `check "LAWS"`: sizes with a model, hidden arithmetic, gold or not.
2. `prove "LAWS" "THEOREM"`: E prover and SPASS. If neither proves it, a counterexample is searched.
3. `lean "LAWS" "THEOREM"`: translates E's proof to Lean and has Lean check it. Only `lean: checked` counts.

Always write brackets: `x*(y*z)`. Separate laws with `;`. Theorems may be `x*y=y -> x=z` or `exists z: z*x=z`.
Lean does not handle `exists` yet, and some long proofs fail to translate. That is a limit of the tool, not evidence against the theorem.
"No arithmetic" covers primes up to 61 and 2x2 matrices modulo 2 and 3. Say so.

If it prints `lean: not installed` (a new machine), install it in a new empty folder, then try again:
`curl -sSL -o elan.tgz https://github.com/leanprover/elan/releases/latest/download/elan-x86_64-unknown-linux-gnu.tar.gz && tar xzf elan.tgz && ./elan-init -y --default-toolchain none && ~/.elan/bin/elan toolchain install leanprover/lean4:v4.24.0`

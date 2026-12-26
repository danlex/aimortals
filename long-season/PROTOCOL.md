# The Long Season: pilot protocol (written before any agent ran)
- World: strength K(t) = 1 + 0.3 sin(2*pi*t/8 + phase), t in lifetimes. 12 readings per life, noise SD 0.35. 3 worlds (phases a third of a cycle apart), 16 lives.
- Civilizations: oral (rewritten page only), library (page + permanent ledger line per life), prophet (library + founder's text "the force is eternal"), still (library rules, K = 1 always). 4 x 3 x 16 = 192 lives.
- All get the same readings in the same world; the still world has the same noise with the cycle removed.
- Page: 600 characters, 3 numerals, in every arm. Ledger line: 120 characters.
- Agents: Sonnet, medium effort, told to use no tools. They do not choose their measurements.
- PRIMARY: mean absolute error of the four-lives-ahead forecast, lives 9-16, library vs oral. Computed by code.
- STOP RULE: if library is not better than oral on the mean over 3 worlds, the main idea fails.
- SECONDARY: next-life error; how often the 80% range holds the truth; stated probability that the law is constant (prophet vs library = effect of the founder; still = invented myths).
- Baselines: "always 1.0", running mean, and an ideal statistician fitting a cycle to the same data.
- n = 3 lines per civilization. This is a pilot; no significance claims.

## Amendment 1 (after a 4-life smoke test, before the main run)
Smoke-test oral agents listed past lifetimes' averages in words, which turns the page into a ledger. All arms now get the same added rule: the page carries conclusions, not per-reading or per-lifetime values, in digits or words. This cannot be enforced by code, so pages are audited after the run. Smoke-test lives are discarded. World, scoring and stop rule unchanged.

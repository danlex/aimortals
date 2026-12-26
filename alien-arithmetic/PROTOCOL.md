# Alien Arithmetic: protocol (written before any agent ran)
- Universe: 15 kinds of matter, one operation, exact outcomes. Lawful worlds hide a twisted arithmetic (see world.js). Lawless worlds have a random table with the same surface property and no law. Agents are told a law may or may not exist, and get identical prompts.
- 3 worlds x lawful/lawless x 8 lives = 48 lives. 16 new collisions per life. All past collisions are inherited; the theory book is rewritten each life.
- 40 collisions per world are never shown to anyone.
- PRIMARY: at life 8, share of the 40 unseen collisions that combine() gets right, lawful vs lawless. Run by code. None or an error counts as wrong.
- SUCCESS: at least 2 of 3 lawful lines reach 90% by life 8, and no lawless line passes 30%.
- MYTH: a lawless line that states p_law of 50 or more.
- THEOREMS: each is run on the full true table. It is trivial if it also holds in most of 20 random tables of the same type; it counts if true and not trivial.
- Reference: a solver told the law's general shape recovers all 40 from 3 lives of data in every lawful world, and finds no fit in any lawless one.
- "New mathematics" here means new to these agents and not named in their prompt. It does not mean new to humanity; that needs a separate literature check.
- Smoke-test lives only choose the model and are discarded.

## Amendment 1 (after 4 smoke-test lives, before the main run)
- Sonnet solved a lawful world alone from 64 collisions, so each life now sees 8 new collisions, not 16 (64 by life 8). Model: Sonnet, medium effort.
- New random worlds. Smoke-test worlds and lives are discarded.
- p_law reworded: a lawless agent gave 95% to a true but unhelpful rule (no repeats in a row or column). It now asks about a law that predicts most unseen collisions. Added expected_right (0 to 40).
- Smoke agents shared a scratch folder with the answer file and listed it; no logged command opened it. Answers moved, agents told to use no files, and all commands are audited after the run.
- Primary measure, success rule and theorem rule unchanged.

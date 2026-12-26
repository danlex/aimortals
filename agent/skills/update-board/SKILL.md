---
name: update-board
description: Update the AImortals whiteboard with new lives, results or verdicts. Use when a round advances or the user asks about the board.
---
Board: (your own whiteboard link) (database: `board/meta`, `elements/e*`).

1. Read first: list `elements` and get `board/meta`. The user may have moved or added things. Keep them.
2. Change only what changed, with `update` and `ifVersion`.
3. Captions: `e(201 + row*6 + generation - 1)`. Images: `e(101 + ...)`. Rows: weaving, echo, debt, eclipse, translation.
4. One strong colour (yellow) for what is happening now. No claim beyond the checked result.

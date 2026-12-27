# Engine slice checklist (every engine ruling links it; a ruling adds only its own risky cases and `docs/CODE_MAP.md` entries)

## Tests, per new shape
- The behaviour, citing the CR rule; `FuzzTests.ValidateState`; replay from the log gives the same state.
- An ablation shown failing (the test fails without the part it names).
- One shape file with the **whole** real card passing `check-card`; the player surface shows and answers what is new.
- "It", "that much", "the result": test with a number other than 1, on the right object.
- 616.1 choices: both orders. A simultaneous event: two members at once.
- Each `[wotc]` ruling that affects play gets a test citing its date (`tools/card_rulings.py` in mtg-reviewer). No ruling and not obvious: list it for the user.
- A card using only existing mechanics gets the `check-card` test on the whole card, no engine test.

## Test cards and random games
- A card with a real name has its printed name, cost, types, power/toughness and text; a simplified one gets a made-up name.
- Random games stay 1,000. New cards join through `ShapeFilePrefixes`; no floor is lowered; each is played and its ability used (else copies or lands in `ShapePartners`).
- A slice that gives existing seeds to new cards compares what those games reached before and after.

## Finishing
- No supported card lost and no slowdown (user). Start no card that a limit would cut off midway.
- Out of room: stop after a complete card, push with a short hand-off note.
- A card that turns out to need a walkthrough area that has none: drop it and say so.
- Report also has: CI link, `card | shape | built or why not`, bugs found in your own work, what Play's bots must answer, time per action, 2–3 Magic scenarios to check.

# Engine slice checklist (every engine ruling links here; it holds only what is the same each time)

Replaces the "Tests" and "Process" lists that engine rulings repeated up to E9b. A ruling adds only its own risky cases and names the `docs/CODE_MAP.md` entries its slice needs (what is not an entry, it says to search for). It does not repeat this list. Where the engine's `CLAUDE.md` says otherwise, it wins.

## Tests, per new shape
- The behaviour, citing the CR rule. `FuzzTests.ValidateState`, and replay from the log gives the same state.
- An ablation shown failing (the test fails without the part it names).
- One shape file with the **whole** real card, passing `check-card`; the player surface shows and answers what is new.
- A trigger that says "it", "that much" or "the result" is tested with a number other than 1 and on the right object.
- 616.1 choices: both orders. A simultaneous event: two members at once.
- Each `[wotc]` ruling that affects play gets a test that cites its date (`python3 tools/card_rulings.py "<card>"` in mtg-reviewer). No ruling and not obvious: list it in the report for the user; don't decide it.
- **A card, or part of one, that uses only existing mechanics** gets the load-and-check test (`check-card` on the whole card), no engine test of its own.

## Test copies of real cards
- A test card with a real name has that card's name, cost, types, power/toughness and text, checked against the relayed card data. A simplified card gets a made-up name.

## Random games
- 1,000 in total, however many cards there are. New cards join the rotation (file prefix in `ShapeFilePrefixes`); no games are added, no floor is lowered.
- **A slice that gives existing games (`seed % n`) to its new cards** compares what those games reached before and after (`fuzz-games` on those seeds in both builds, about a minute): a floor can rest on one of them. PR 47 lost `activationPaused` that way (seed 135).
- "Was played" and "ability used" hold for each new card. At 0, give it copies or lands of its colour (`ShapePartners`).

## Running and finishing
- Run the tests for what you changed plus about 20 random games. CI runs the full suite and the 1,000 games. Don't watch CI.
- One build session, two at most, 300k tokens as a ceiling. Few, big steps; quiet output, failures in full. Out of room: stop after a complete card, push with a short hand-off note.
- A row that turns out to need casting, replacement, layers, copy, pause/resume or a new kind of decision, and has no walkthrough: drop it and say so.
- Report (the slice's only record; it links the ruling at its commit, which the engine no longer copies): CI link, `card | shape | built or why not`, deviations, bugs found in your own work, skips, capabilities diff, what Play's bots must answer, time per action, 2-3 Magic scenarios to check. Never merge.

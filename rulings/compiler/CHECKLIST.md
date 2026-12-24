# Compiler slice checklist (rulings link it; it holds only what is the same each time)

Replaces the script, test and process lists that compiler rulings repeated up to C11. A ruling adds its pin, its cards and their risky cases. Where the compiler's `CLAUDE.md` says otherwise, it wins.

## Cards and tests
- A card counts when it passes the engine checker and the text check. A card that misses is reported with the checker's reason. Other cards the same shapes cover whole come along.
- A listed manifest shape is taken only as listed: every field, nothing more (C3). A test for each new shape and each refusal by name (C4, C8).
- Every number and word comes from the text: test a shape with unequal numbers ("+1/+0 for each" was once read as +1/+1).
- Compare `card-status.tsv` before and after the re-pin alone; name every card lost and why.
- Regenerate outputs, decks and the corpus line.

## Every new deck card is played by `tools/play_cards.py`, in CI
- A real game on the pinned engine, every ability and mode used. Compare what changed (life, cards, counters, mana, power, tapped, zones, who chose) with the card text and Wizards rulings, never with the compiled JSON or what the engine did. If they disagree, report it.
- Numbers other than 1; conditions once true and once false; exact values, never "at least".
- **Every check can fail.** On a copy with the ability or mode removed, the script fails (`--mutants`; say so where the card can't load without it). Also change one detail of the compiled card (duration, "you control", "an opponent controls") and see a check fail.
- Every "can't", "nothing happens" or "not yet" has a control in the same script where it does happen: same setup, with the means to do it, on the turn where it could. A "can't" on the opponent's turn or with an empty mana pool proves nothing.
- The relayed `MtgEngine.dll`, public members only, no reflection. Same result every run, no network.
- An engine fault goes in the report with the card, what was played and what happened; the card then counts as not supported.

## Running and finishing
- One build session. Run the tests for your change; CI runs everything, on pull requests and `main` only. Push, open the PR, stop.
- Out of room: finish the script for the cards you have rather than adding cards without it.
- Report: link this list and the ruling at their commit (don't copy them into the repo), deck lines before and after, cards lost, engine faults, skips. `HANDOFF.md` keeps only what the next builder needs.
- A new module is named after what it reads, not the slice.
- The repo is public: nothing from Forge's files, no personal details. No Magic reading from memory: cite the rule or list it for the user.

# Compiler ruling — C10: re-pin, ten deck cards, and every new deck card played

Date: 2026-12-24 · **Builder model: Sonnet. Reviewer model: Sonnet.** Walkthrough: no (START §10.5). Milestone 3; compiler half of engine E10 and the ward slice.
**Final: start now.** E10 (0.3.59) and ward (0.3.60) are merged. **Pin engine 0.3.60, DSL 0.42**, from `relay/engine-contract-0.3.60/` and `relay/engine-checkcard-0.3.60/`. Don't read the 0.3.59 folders: their copy of v0.42 is out of date.

**In plain terms:** ten more of your deck cards become playable, and from now on a script plays each new deck card and checks that it does what the card says. Rakish Heir is why: its text was right, but its counter never appeared.

## Goal 1: the cards
Arena of Glory, Balin, Loremaster, Duergar Mine-Captain (Dain) · Sphere of Safety (Frodo) · Three Tree City, Esper Sentinel (Samurai) · Component Pouch, Savage Ventmaw, Sword of Hours, Vexing Puzzlebox (Vrondiss).

**Done when** all ten pass the engine checker and the text check: **Dain 66 → 69/79, Frodo 64 → 65/76, Slow Samurai 57 → 59/73, Vrondiss 53 → 57/77.** Esper Sentinel is in: ward built it (`ENGINE-2026-12-24-5305ba7-review.md`). A card that misses is reported with the checker's reason. Other cards the same shapes cover whole come along.

**Exact, shared with the engine:** `COMPILER_README.md`, "Engine 0.3.60" and "Engine 0.3.59", and the manifest keys `abilityShapes`, `eventReferences`, `triggerAddManaNot`. Esper Sentinel needs `trigger.nth: 1` and the shape `drawUnlessPaid`, whose `generic` is this creature's power. A listed shape is taken only as listed: every field, nothing more. Read them from the manifest (C3).
**Cards that drop out:** the engine now refuses "it" and "that much" on an event that doesn't supply them. The engine reviews checked the four decks and 375 other cards and found none lost; the whole corpus wasn't checked. Compare `card-status.tsv` before and after the re-pin alone, and name each card lost and why. Such a card did nothing before; it stays refused unless the compiler wrote it wrongly.

## Goal 2: a script plays every newly supported deck card
**Done when:**
1. Each of the ten is played in a real game on the pinned engine, in CI, and every ability on the card is used at least once. The script compares what changed (life, cards, counters, mana, power, tapped or not, zones, whose choice it was) with what the text says should change.
2. Where the text has a number that can vary ("that many", "X", "equal to"), it is played with a number other than 1. Where the text has a condition, it is played once true and once false.
3. The Wizards rulings listed below are among the things played.
4. **It catches Rakish Heir:** the same kind of script fails for Rakish Heir on the 0.3.58 engine (no counter) and passes on the new pin. Do this once, by hand, and show both lines in the report.
5. A newly supported deck card without a script fails CI. Older deck cards are listed as not played yet; they are not part of this slice.

**Hard limits:**
- What should happen is written from the official text and rulings, never from the compiled JSON or from what the engine did. If the two disagree, report it; don't change the expectation to match.
- The engine is used as given: the relayed `MtgEngine.dll`, its public members only, no reflection, no copy of its source. `NewGame` takes any deck list, so a script can bring the lands and helper cards it needs.
- Same result every run (fixed seeds, C5), no network (C1), a few minutes in CI at most.
- One general player with a short description per card, not a program per card.
- An engine fault found this way goes in the report with the card, what was played and what happened. The card then counts as not supported until it is fixed.

**Known, not yours to fix:** the checker still fails Shattered Angel (engine, convoke slice).

**Rulings to play:** Sword of Hours 2021-07-23 (the creature died: rolled, nothing doubled) · Vexing Puzzlebox 2022-06-10 (mana at once, no stack, the counters come after) · Savage Ventmaw 2015-02-25 (the mana stays when it leaves, gone next turn) · Arena of Glory 2024-06-07 (two creature spells both get haste) · Duergar Mine-Captain 2008-08-01 (not while untapped; a creature that attacks later gets nothing) · Balin 2026-06-29 (an empty hand may be discarded) · Esper Sentinel 2021-06-18 (power 0: {0} is asked, and you draw if they decline; it died: its last power counts).

## Also
- `docs/WORKING.md` "Docs lint" says "this file" and "above" where it means `CLAUDE.md`.
- C3, C4, C8: a test for each new shape and each refusal by name. Regenerate the outputs, decks and corpus line.

If the session runs short, finish goal 2 for the cards you have rather than adding cards without it.
One build session. Run the tests for your change; CI runs everything. Push, open the PR, stop. Nothing from Forge's files and no personal details: the repo is public. No Magic reading is decided from memory: cite the rule or list it for the user.

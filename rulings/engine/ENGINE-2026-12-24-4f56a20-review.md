# Review: engine PR 36, E10 mana, dice and counted amounts (head `4f56a20`)

**Verdict: approved and merged** (`769ed09`). Date: 2026-12-24. Reviewer: Opus, one fresh session (Duet), which did not build it. Ruling: `ENGINE-2026-12-23-e10-mana-dice-counts.md`. Engine 0.3.59, DSL v0.42 (open), D93, INT-57, INT-58, PlayerApi 1.15.0.
CI at the head, all green: 1,493 tests (1,483 in `suite`, 10 in `surface`), 1,000 random games, `dist-check`, `lint` (https://github.com/Natheddai/mtg-engine/actions/runs/51548129128).

**In plain terms:** the engine is fast again and plays nine more deck cards: Savage Ventmaw, Component Pouch, Vexing Puzzlebox, Sword of Hours (Vrondiss); Balin, Arena of Glory, Duergar Mine-Captain (Dain); Three Tree City (Slow Samurai); Sphere of Safety (Frodo). They count in the deck lines after the next compiler slice.

## Checked
- The `src/MtgEngine` diff, the new tests, the v0.42 schema (field by field against v0.41: additions only, each marked v0.42), `ManifestOracle.cs` and `Describe.cs`.
- The nine shape files against the card text and every Wizards ruling on those cards.
- Run here: `Test_E10_` 26, `Test_Story_` 6, `RealCard` 4, `Test_Inv` 28, all pass. Fault put into the code (the combat damage trigger forgets its creature; no roll while paying): 4 of the 26 fail.
- **No card lost to the stricter refusals:** `check-card` gives the same verdict as 0.3.58 for every card of the four published decks, and for 375 supported cards compiled for this review: all 48 that say "it" or "that much" or make mana from a trigger, and 300 others.
- **Speed:** random games 0-24 took 51.3 s before and 19.9 s now, on one machine, with the same reach counts.
- **I11 and I23 lists: accepted.** `DerivedController` reads the same memoised layer pass (613.1b) as `Derive24`, and the stored controller only when no layer 2 or 4 effect exists.
- **`AbilityShapes`: accepted for now** (recorded in D93). No card is named (I9), but each pattern is a whole ability, and `rollThenDouble`, `discardHandDrawDamage` and `rollForCounters` fit one card each. General form: an effect list whose parts each take an amount and a condition; for the schema review after milestone 3. Until then a slice widens the general list first and adds a pattern only when that fails.
- `CLAUDE.md` was shortened; every rule taken out is in `CONTRIBUTING.md`.

## The four points of the stopped review
| Point | Real? | Older than E10? | Supported card? | Evidence |
|---|---|---|---|---|
| 1. A mana ability that sacrifices its source and rolls never rolls while paying | yes | **no, new:** before E10 such an ability wasn't offered while paying at all | none; no legal card has the shape (only Vexing Puzzlebox makes mana and rolls, and it stays) | played: mana, no roll. `CommitSources` (`EngineManaPayment.cs`) calls `RollWithMana` only when the source stays. At priority it does roll. 605.3b |
| 2. "One or more creatures deal combat damage to a player", two players hit: one trigger | yes | yes: one trigger on `943064d` too; new in E10 is that it carries both players' damage added up | none of 4,276 | played with three players. `QueueWatcher` (`EngineWatchers.cs`). 603.2c; rulings 2019-10-04 (Keeper of Fables), 2023-09-01 (Alela, Cunning Conqueror) |
| 3. Ignored dice not tested, not reported | yes | not a fault in play: nothing in the engine can ignore a die | none | 706.6; ruling 2022-06-10. The ruling asked for the test, so the report should have said it was skipped |
| 4. The checker fails Shattered Angel | yes | yes: same answer from 0.3.58 | it is the card; it loads, and only the check is wrong | with `controller: you` it passes; the blank land only ever enters under player 0 |

None blocks. 1, 2 and 4 are in step 1 of `ENGINE-2026-12-24-convoke.md`; 3 is with Barbarian Class in `ENGINE-2026-12-24-cast-while-resolving.md`, the first card that ignores a die. Tests to paste: `notes/e10-review-probes.cs.txt`.

## Also seen, not blocking
- Two rulings the slice relies on had no test: Ventmaw's mana after Ventmaw left (2015-02-25), and an exerted land untapped before the untap step (2024-06-07). Both played here and right; in the same probes file.
- "Doubling" with an effect that changes the number of counters (701.10e) has no test: no such effect exists yet (declared in D93).

## Against the stopped review
Same verdict. It did not say that point 1 is new with E10. Its open items (schema, `ManifestOracle.cs`, `Describe.cs`, speed) are covered above.

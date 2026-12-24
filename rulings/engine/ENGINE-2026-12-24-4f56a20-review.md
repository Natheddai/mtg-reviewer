# Review — E10 (engine PR 36, head `4f56a20`): approved

Date: 2026-12-24 · Reviewer: Opus, one fresh session.
**Stopped by the user, 2026-12-24 08:55 UTC: Duet takes over mtg-engine.** PR 36 was not merged or commented on by this session. CI on the head had not finished when last read (08:49 UTC): games 500, games 750 and suite still running, the rest green.
Ruling: `ENGINE-2026-12-23-e10-mana-dice-counts.md`. Engine 0.3.59, DSL v0.42 (stays open), D93, INT-57, INT-58, PlayerApi 1.15.0.

**In plain terms:** the engine is back to its old speed and can play nine more deck cards: Savage Ventmaw, Component Pouch, Vexing Puzzlebox, Sword of Hours (Vrondiss); Balin, Arena of Glory, Duergar Mine-Captain (Dain); Three Tree City (Slow Samurai); Sphere of Safety (Frodo). They count in the deck lines after the next compiler slice.

## The rulings the user named (2026-12-23 23:19)
| Ruling | Test | |
|---|---|---|
| Puzzlebox: a number added to the roll counts | `Test_E10_RollTrigger_KnowsTheResult` (added through a test switch: no card adds to a roll yet) | tested |
| Puzzlebox: mana ability, no stack, counters still come | `Test_E10_Puzzlebox_ManaAbilityRolls`, `_WhilePayingForASpell` | tested |
| Puzzlebox: ignored dice don't count | none: nothing in the engine can ignore a die yet, and **the report didn't say so** | **not tested**; now required in the Barbarian Class row of `ENGINE-2026-12-24-cast-while-resolving.md` |
| Sword: creature died, the d12 is still rolled, nothing doubled | `Test_E10_SwordOfHours_DoubleStrike_Died_Split` | tested |
| Sword: double strike, each with its own damage | same test: 2, then 3 | tested |
| Sword: doubling puts that many more on, so replacement effects apply | the doubling is tested; no effect that changes a number of counters exists yet (declared in D93) | half |
| Storied: same moment, third permanent leaves at once (2026-06-29) | `Test_Story_ThirdPermanentLeavesAtOnce` and five more, each game played with and without the shortcut and the logs compared | tested |

## Checked
- The whole `src/MtgEngine` diff, the new tests, and the nine shape files against the stored card text and all their Wizards rulings (106.4, 106.6, 500.5, 502.3, 508.1h, 603.3, 605.1a, 605.3b, 611.2c, 701.10e, 701.43, 702.195, 706.2).
- **Savage Ventmaw makes its mana:** played; six mana, still six in the second main phase after Ventmaw left, none next turn.
- Run here: `Test_E10_` 26, `Test_Story_` 6, `RealCard` 4, all pass. Two faults put into the code: no object on the combat damage trigger (3 tests fail), storied looked for only in effects (4 fail).
- The published decks (`compiler-decks-8e6059a`): `check-card` gives the same verdict for every card as 0.3.58, so the new refusals cost no deck card.
- **`AbilityShapes`: accepted for now.** No card is named (I9) and one table feeds checker, loader, reducer and oracle. Three patterns are shaped by one card: `rollThenDouble`, `discardHandDrawDamage`, `rollForCounters`. The general form is an effect list whose parts each take an amount and a condition; it belongs to the schema review after milestone 3. A new slice should widen the general list first and add a pattern only when that fails.
- **I11 and I23 lists: accepted.** `DerivedController` reads the same memoised layer pass (613.1b) as `Derive24`, and the stored controller only when no layer 2 or 4 effect exists. It is still the one reader of who controls a permanent.
- **`CLAUDE.md` shortened: no rule lost.** Every removed clause is in `CONTRIBUTING.md` word for word (`tools/removed_lines.py`, seven hits, all moved text).
- The convoke ruling said "unless E10 has already done so": now it says which of the three payment mistakes remain (the first two).

## Findings (none blocks)
1. A mana ability that sacrifices its source and rolls a die never rolls when used while paying (played). No supported card. To convoke, step 1.
2. "One or more creatures deal combat damage to a player" with two players hit: one trigger with all the damage, should be one for each player (played; older than E10, but E10 now adds the amounts up). No supported card. To convoke, step 1.
3. The ignored-dice ruling was neither tested nor reported (table above).
4. Shattered Angel still fails in the checker (known). To convoke, step 1.

## Not checked
The v0.42 schema file, `ManifestOracle.cs` and `Describe.cs` were not read line by line. The builder's time per action (0.535 ms) was not measured again; CI times agree with it.

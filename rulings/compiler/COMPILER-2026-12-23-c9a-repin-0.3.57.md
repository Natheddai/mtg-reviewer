# Compiler ruling — C9a: re-pin to engine 0.3.57, seven deck cards with equip and casting costs

**DRAFT, do not start.** One compiler slice covers E9a and E9b with a single re-pin to 0.3.58 (user, 2026-12-23 22:06 UTC). The E9b review widens this ruling; until then the 0.3.57 numbers below are provisional. Add findings 1–4 of `COMPILER-2026-12-23-d1d23a8-review.md` (C8e).

Date: 2026-12-23 · **Builder model: Sonnet. Reviewer model: Sonnet.** Walkthrough: no (START §10.5). Milestone 3; compiler half of engine E9a. **Starts after C8e merges.**

**In plain terms:** the engine can now play seven more of your deck cards. This slice teaches the compiler to write them. Nothing is needed from you.

## 1. Re-pin 0.3.56 → 0.3.57, DSL 0.39 → 0.40
Vendor from `relay/engine-contract-0.3.57/` and `relay/engine-checkcard-0.3.57/` (only what code or tests read, unchanged, sums checked). `COMPILER_README.md` "0.3.57" gives the JSON; where it and this table differ, it wins. Read the manifest tables, don't copy them (C3).

**Watch for cards that drop out (engine review F5):** the engine now refuses, in every DSL version, a card that reads "the chosen" type or colour without choosing one (607.2d). The schema-diff doesn't show this. Compare `card-status.tsv` before and after the re-pin alone; list every card that lost support and why. A card that has the entry choice printed must be fixed in the compiler; one that never chooses stays refused.

## 2. The seven deck cards
| Card | Shape |
|---|---|
| Kíli | static `freeFirstEquip` with an enduring story; "whenever … enters" draw with `limit: oncePerTurn` |
| Bruenor | `freeFirstEquip`; +2/+0 for each attached Equipment |
| Forge Anew | entry return of an Equipment card; `equipAtInstantSpeed` on your turn; `freeFirstEquip` on your turn |
| Puresteel Paladin | draw on Equipment entering; `equip {0}` granted with three or more artifacts |
| Flawless Maneuver | `alternativeCost` {0} while you control a commander |
| Cyan | cost {1} less for each creature card in your graveyard; trigger `leavesGraveyard` |
| Excalibur | cost less by the total mana value of `historic` permanents; equip legendary creature |

Take each card's exact words from the oracle file, not from this table.

## 3. The same sentences on other cards
Recount from `card-status.tsv` after C8e and take those these shapes cover whole. Refuse by name what the engine refuses: any other alternative cost or condition, `limit` outside a printed "whenever a permanent enters", "do this only once each turn" (603.2h, a different ability), `historic: false`. Equip is always written with the keyword, never as a plain activated ability.

## 4. Rules and pass bar
C3, C4, C8: one test per shape and per named refusal. Stamp 0.40 (C6). Regenerate `output/v06/`, deck reports, corpus line and `card-status.tsv`. **Pass bar:** all seven cards supported in every deck that holds them, on top of C8e's result: Dain +3, Frodo +2, Samurai +2; a card that misses is reported with the checker's reason.

## Process
As in `COMPILER-2026-12-23-c8c-repin-0.3.54.md`, "Process". Install .NET first, and state in the report that no card test skipped the engine checker. Check the last CI run before opening the PR and name any failing test in the PR and the report.

# E9a review, tests half — engine PR 33, head 930f6dc

2026-12-23. Tests and shared files only; the rules half is a separate note. **Blocking findings: none.**

## Run here (Debug build of 930f6dc)
- `Test_E9a_`: 22 passed, 0 failed.
- Five extra tests of mine (`notes/e9a-review-probes.cs.txt`): 5 passed. They cover gaps T1-T5 below, so those are missing tests, not found bugs. No ablation was made for them.
- `check-contract.sh`: contract fresh. docs-lint: OK.
- `Test_PS15_TargetsRequired_...`: my run hit a 100 s limit and gave no result. Judged by reading; CI must show it.
- CI at 18:53Z: `lint` and `dist-check` success, `test` still running (two runs).

## 1. Tests against the ruling
| Card | Proved by the PR's tests | Missing |
|---|---|---|
| Kíli | draw once each turn, two at once, next turn, new object, Bifur both orders, ablations; no story gives no {0} | {0} *with* a story: only in random games (2 free equips) |
| Bruenor | one {0} from two permits (stand-in cards) | +2/+0 per Equipment, though the ruling says "still test" (T5) |
| Forge Anew | equip in own upkeep, refused on an opponent's turn, ablation | T1-T3, T6 |
| Puresteel Paladin | second equip only with three artifacts; granted equip counts as the first | T4; its draw only in random games (1 use) |
| Flawless Maneuver | none / own / opponent's commander, cost increase, printed cost, lasts until end of turn | T7 |
| Cyan | one trigger per event, noncreature card, look-back, two commanders in one check; reduction leaves {W} | reduction checked only as a computed total, never by a real cast; T7 |
| Excalibur | historic total; loads | equip on legendary creature only, +10/+0 (T5) |

All **not blocking**:
- **T1. Late arrival (INT-55).** Nothing tests an equip made *before* the permanent arrives, nor that the count resets next turn. INTERPRETATIONS.md names `Test_E9a_FreeFirstEquip_OncePerTurn` for it, which has both permits out from the start: wrong pointer. Probe passes.
- **T2. Printed cost for the first uses it up.** Asked by the ruling, not tested. Probe passes.
- **T3. Second equip with something on the stack.** `OncePerTurn` accepts "refused" or "no {0} question", so it does not show that the second equip can be made at full price. Probe passes (an ability on the stack; not a spell).
- **T4. Metalcraft lost with the ability on the stack.** Asked by the ruling. The Puresteel test's comment claims it (113.7a) but no artifact ever leaves. Probe passes, with an artifact and Puresteel both gone.
- **T5. Bruenor's bonus; Excalibur's target.** Probe passes: 2 + 10 + 2 = 14 power, a creature without Equipment gets nothing, a nonlegendary creature and a legendary noncreature are refused.
- **T6. Not tested, not probed:** with Forge Anew, a non-equip sorcery-speed ability must stay refused at instant speed (ruling, row 2).
- **T7. Not tested, not probed** (walkthrough §7 list): cancelled or previewed equip leaves the count at 0; {0} instead of a non-mana equip cost; {0} plus ward; commander sacrificed for mana after the choice; a real cast of Cyan, also from the graveyard. The generic leave and preview suites may cover part of the first.

Suggested: the E9b builder pastes the five probes in, corrects the INT-55 pointer and adds T6, plus T7's Cyan cast.

## 2. Existing tests changed: none weakened
- **`Test_PS15_TargetsRequired`: justified.** The cost is announced at 601.2b, targets at 601.2c (602.2b for equip). The old line compared the very next request. Now every affordable option is tried on its own fork, must be accepted, and each must give the promised target count: stricter for these cards, unchanged for all others. Small gap: `costAsked` is printed but not asserted above zero.
- `Test_CM2_Loader`: justified. "historic" was the only `notExpressible` entry and is now built; the test asserts an empty list and that Excalibur loads.
- `B3EntryTests` loader card: justified. It gained the entry choice that 607.2d now requires.
- `BatchE8bTests` / `e8b-orcrist.json`: the shape now has cost {3}, +2/+2 and trample, so the blocked case needs a toughness-5 blocker to keep damage off the player. Same assertion. **Not checked:** Orcrist's text against the real card.
- `LeaveForced`, `LeaveTests`, `CardTextCoverageTests`: additions only. The other twelve test files: version numbers only.
- `CheckCard.cs` was not read line by line; its Kíli test fails without the limit, as it should.

## 3. Random games
- `e9a-` is in `ShapeFilePrefixes`. "Never used" now covers e9a cards, and every `freeFirstEquip` card must give a free equip. Both answerers pick any affordable cost. No floor or threshold is lowered or removed in the diff.
- **R1, not blocking:** margins are thin (builder's counts: Puresteel 1 use, Excalibur 2, Kíli 2 free equips), so the next regrouping (E9b adds cards) can drop one to 0.
- **R2, not blocking:** Bifur and Thorin Oakenshield got extra copies because regrouping left them unplayed: a reasonable repair, not a lowered floor. Ten older cards are played without ever using their ability; the report says so.
- The 250 games were not rerun here.

## 4. Shared files: agree
Engine 0.3.57, DSL 0.40, PlayerApi 1.13.0 and D91 match in the manifest, `PlayerApi.cs`, PLAYER_API.md, DECISIONS, CHANGELOG, HANDOFF, COMPILER_README and the dist README. Schema, oracle and PLAYER_API copies are byte-identical. dist SHA256SUMS verify; both BUILD.txt name 837ea65, and only dist, report and HANDOFF changed after it. `verdicts-random-2000.jsonl` is identical to main, all lines. examples-v06: version stamp only. HANDOFF 7,712 bytes; O-54 is in the archive.

## For the merging thread
Needs the rules half and a green `test` job on 930f6dc.

# Engine review — PR 12 (`b8ce794`): 0.3.37, card batch 2 (trigger events, counters, trigger targets + batch 1 checker fixes) — **approved**, merged `72e517c`

Date: 2026-12-11 · Reviewer model: Opus · Builder model ruled: Opus (built on Opus) · Ruling built: `ENGINE-2026-12-11-6233943.md` · Roadmap: milestone 3, `notes/card-push-plan.md` batch 2; REVIEWER_STATUS Next item 1.

**In plain terms:** approved and merged. The engine now plays the batch 2 rules (cast, tapped and "becomes the target" triggers, "attacks alone", counters from triggers including hone counters, "that player", "that much", targets for any trigger). Its card checker no longer trips over its own test setup, so the 8 batch 1 cards that were waiting pass it now: I compiled them with the current compiler and ran both checkers myself. They and the batch 2 cards count for your decks once the compiler half lands. Nothing is needed from you.

## What was checked (one batch review, START §3)
- **Commits:** `284637a` ruling verbatim, part 1 `7cd854d`/`8fb42c2`/`dfda47a` (must-fix A1/A2/B1/C1, shape-file gate), part 2 `09c4d64`, `bb00132` dist (nothing outside `dist/` against `09c4d64`), `b8ce794` report + HANDOFF.
- **Ruling changes 1–7:** (1) citation fixed; (2) H4 handled by the second option (printed read kept, O-43 open; `attachedBy` limited to its positions); (3) `Test_B2_Hone_…` covers all the asked cases; (4) `Test_B2_CastSpell_AsCast_…`; (5) `Test_B2_EventAmount_AfterPrevention_…`; (6) shape files written from `COMPILER_README.md`; (7) D70, INT-24..26, O-43, O-44 present; `KeywordsSince` gates `shroud`/`cant_be_blocked` at 0.25 (H3); O-44 declares copies and retargeting don't fire `becomesTarget` (§9 Q5); `TriggerTargetMatches` is gone, one `TriggerTargetLegal` path (O-30's second path closed). Ward on a trigger target: `Test_B2_WardOnTriggerTarget_PaidAtPlacement_UnaffordableRemoved`.
- **The 8 batch 1 cards (reviewer run):** compiled from Oracle text by compiler `main` `e676466` (stamp 0.25): Brotherhood Regalia, Commander's Plate, Dúnedain Blade, Anger, Celestial Armor, Silver Shroud Costume, Konda's Hatamoto, Nagao. Checker 0.3.36 (relay): fail (exit 1) on the three tried; checker 0.3.37 (`dist/`, sums checked): **pass (exit 0) on all 8.** They are freed.
- **CI gate (R-5 per shape):** `BatchShapeCheckCardTests` runs `check-card` on 33 shape files (13 batch 1, 20 batch 2) in gate 1.
- **Reviewer ablation:** removing `WhyUntargetable` from `TriggerTargetLegal`: `Test_B2_` 26/26 still pass; `Test_B1_Protection_TriggeredTarget_PlacementAndRecheck` fails ("expected <89> actual <88> 603.3d"). So the line is pinned, but only by a batch 1 own-creature protection test (finding J1).
- **Fuzz:** 125 games changed, exactly the batch 2 arm; `exclude-batch2` reproduces the old digest byte for byte. No unexplained game (H2's lesson applied).
- **CI on `b8ce794`:** `test` success on both runs, `lint` success on both; nothing failed.

## Findings (none blocks; they go into the batch 3 ruling)
- **J1** Opponents' permanents are newly reachable as trigger targets, but no test pins an opponent's hexproof creature (702.11b) or a shroud one (702.18a) not being offered to a trigger; the `SkipUntargetable` ablation exists and no test uses it. Add one test with that ablation shown failing.
- **J2** The report's ablation list leaves out the `WhyUntargetable` one the walkthrough named; covered by J1.
- **J3** Gate 1 was not re-run after the last test-only fix; CI on the head is the evidence, accepted (as H5).
- The `PlayerSurface` probe fix (a search shows the searcher's own library, 701.23a) is a test flaw, not an engine change: accepted as explained.

## Merge and next
**Merged by this review thread** as `72e517c` (merge commit, guarded on head `b8ce794`; tree equal), under the standing merge rule. Relayed `engine-player-0.3.37`, `engine-checkcard-0.3.37`, `engine-contract-0.3.37` from `72e517c`; removed `engine-player-0.3.36` (pinned by nobody). Next: the compiler half of batch 2 (`COMPILER-2026-12-11-72e517c-batch2.md`), then one compiler review.

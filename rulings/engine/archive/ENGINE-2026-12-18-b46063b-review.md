# Engine review — E6a part 1, PR 22 head `c8a9034` (0.3.47, DSL v0.31)

**Verdict: approved.** `destroy` now takes any permanent, artifact or enchantment as its chosen target (CR 701.8a, 115.1); an indestructible target survives (702.12b); a target that is gone fizzles (608.2b). Part 2 is not built: it stops at a walkthrough, which I approve in part (go-ahead and answers in `ENGINE-2026-12-18-batch6a-part2.md`, builder Opus).

CI on `c8a9034`: lint, dist-check and the `test` job of the push run success; the pull_request run's `test` job also success (both runs, all jobs green).

## Checked
- Code read: one chosen-target destroy path shared by spell, activated and triggered abilities; the word decides the selector (D82, I9: no per-card code). Words are v0.31 only, refused earlier by the checker, the pre-0.6 loader and the manifest oracle. Moves go through `MoveZone` (I6) and the tail runs after a pause.
- Report: gate 1 ALL PASS with 1000 fuzz, gate 2 0 errors, fuzz digest byte-identical to 0.3.46, schema-diff v0.30 to v0.31 minor with 0 breaking, 8 tests `Batch6aDestroyTests` with ValidateState, replay equality and one ablation (`TestDestroyCreatureOnly`). The builder reports 22 failures in its own first full run, caused by the version bump and new words, all fixed and the suite re-run: honest and fine.
- Cards: Duergar Hedge-Mage, Argentum Armor, Hoard-Smelter Dragon pass the checker (`b6a-*.json` in the shapes gate). I did not re-run the suite locally; CI is the evidence.

## Findings
- **Deviation, not blocking:** Blacksmith's Skill, Tyvar's Stand and Magmaquake were left out although the builder says they fit part 1. The report gives no shape or checker result for them. Moved into E6a-2 with a requirement to report each card's shape (I did not verify the shapes myself).
- Walkthrough CR slip (corrected in the part 2 ruling): the choice of discarded cards is part of paying the cost (601.2h), not announced at 601.2b.
- The report's `git status` shows `HANDOFF.md` modified and the report untracked at the time it was written; the pushed head has both committed (`c8a9034`). No action.

## Next
`ENGINE-2026-12-18-batch6a-part2.md` (E6a-2, Opus). Then E6a-3 (zone returns, blinks) and E6a-4 (scry), rulings to follow.

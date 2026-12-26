# Review: engine PR 56, Strionic Resonator and Wyll's Reversal (head `e79fe5b`)

**Verdict: approved and merged** (merge `f484e0a`), no fix round. Date: 2026-12-26. Reviewer: Opus, one session (MtG Builder), which did not build it. Ruling: `ENGINE-2026-12-26-stack-copies.md`, rows 0 to 4; row 5 (Chaos Dragon) dropped as the ruling allows. Engine 0.3.79, DSL v0.48 (v0.47 frozen), D116, PlayerApi 1.33.0; O-44 closed, O-82 and O-83 opened.
CI, all jobs green on the head (1,963 tests in the suite, 0 failed) and the 1,000 random games: https://github.com/Natheddai/mtg-engine/actions/runs/51885857347

**In plain terms:** Strionic Resonator makes one of your triggered abilities happen twice. Wyll's Reversal points a spell or ability at something else and, with 15 or more, copies it too.

## Checked
- The whole `src/MtgEngine` diff against the ruling and the invariants, `StackCopyTests`, D116 and the report. No defect found.
- **The changed older games.** Seeds 0 to 199 replayed on 0.3.78 and 0.3.79, both built here: exactly the seven the report names differ (6, 20, 29, 84, 103, 148, 189). Three have new decks. The four older ones have two stated causes that the code confirms: a copied permanent spell becomes a token (608.3f; seeds 6, 103), and a copy spell may now copy an Aura spell (29, 189). I didn't trace the four games event by event.
- On a Release build of the head: `StackCopyTests` 23, `AuraTests` 54, `WardTests` 26, `LayerReadMemoTests` 8, `LeaveTests` 4, `RealCardTests` 4, `ManifestFlip` 8, `Test_Inv` 28, all pass; `check-card` passes both cards. The files in `dist/` match their sums.
- **Not checked here:** the memory numbers (+0.35% and +0.33%, limit 0.5%) and the 873 card files with the same verdict. Both are the builder's word.

## The two readings
- **Ward and Wyll's Reversal:** right by the rules' words. "Becomes the target" happens once and doesn't trigger again while it stays so (603.2e); ward uses those words (702.21a), and a target may be left unchanged (115.7d). No card ruling speaks of it.
- **Chaos Dragon and ties:** right by the card's own words, "if one or more opponents had the highest result". The ruling of 2021-07-23 frees it only if you rolled higher than all opponents.

## Found, doesn't stop the merge
Some rule numbers in comments are off: 115.7e says only that the final set counts, not for whom targets are judged (D116, `JudgeOf`); choosing new targets for a copy is 707.10c. Correct them when those lines are next touched.

## The report's Magic scenarios
All three are right.

## For the compiler (Builder)
Strionic Resonator (Frodo) and Wyll's Reversal (Vrondiss): `COMPILER_README.md`, "Engine 0.3.79". They come after C15, which pins 0.3.78.

## For Play
`ChooseCopyTargetsRequest`: `Original` says whether it asks for the spell itself or the copy, and the page must say so; `Current` holds the present targets, and `Options` may be fewer. The empty answer keeps all. The bots need a rule for when Strionic Resonator is worth using.

## Next
**Slice 10b:** `ENGINE-2026-12-26-chaos-dragon-wording.md`: Chaos Dragon, and the 35 cards that still read wrong.

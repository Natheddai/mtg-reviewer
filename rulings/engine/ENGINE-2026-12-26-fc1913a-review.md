# Review: engine PR 55, big boards at a normal pace, Mask of Memory (head `fc1913a`)

**Verdict: approved and merged** (merge `b40424f`), one fix round. Date: 2026-12-26. Reviewer: Opus, one session (MtG Builder), which did not build it. Ruling: `ENGINE-2026-12-25-slow-boards.md`, whole. Engine 0.3.78, D115; O-69 and O-52 closed. No change to the DSL (v0.47) or PlayerApi (1.32.0).
CI, all jobs green on the head, the whole suite in one process and the 1,000 random games included: https://github.com/Natheddai/mtg-engine/actions/runs/51874037961 (1,939 tests passed, 0 failed).

**In plain terms:** the game that never ended now ends in about three minutes. Mask of Memory asks the player who controls the Mask, also when someone else controls the creature.

## Checked
On `e031f68`; the engine's code is the same in `fc1913a`.
- The whole `src/MtgEngine` diff against the ruling and invariants I2, I10, I21, and the new tests. What is remembered belongs to one state and is only used for that state's own objects.
- **Play game 9757,** played with Play 0.7.0 on both engines, built here: at 14 turns a seat 17 s became 9 s, at 20 turns 47 s became 17 s, with the same records but for the engine's version. The whole game (60 turns a seat) ended in 176 s: won by a bot, replay matches, no agent error.
- **Logs:** 60 random games (seeds 300 to 359) on both engines with the old Mask file: the same.
- `LayerReadMemoTests` 7 of 7, `MaskOfMemory` 1 of 1. The files in `dist/` match their sums.
- **Not checked here:** the builder's memory numbers (26% less), and the comparison of all 1,000 games' logs with 0.3.77. Both are the builder's word.

## Found, stopped the merge
CI was red on the first head, `e031f68`: seven tests still expected engine version 0.3.77. The builder's whole run was before the version changed. Fixed in `fc1913a`: only that number in the seven tests, and one line in the report.

## Found, doesn't stop the merge
One guard is tested by nothing I ran: without the check that an object is the state's own (`ReferenceEquals`), `LayerReadMemo`, `LayerTests`, `Copy` and `PreviewTests` still pass. The code is right; the test is row 0 of slice 10. The rest of the suite was not run without it.

## The report's Magic scenarios
All three are right. The second is a weak example: a 4/4 survives 3 damage with or without the bonus.

## For the compiler (Builder)
Mask of Memory has a new form: `COMPILER_README.md`, "Engine 0.3.78". Until it is used, the card plays as before.

## For Play
Nothing must change. After the re-pin game 9757 can go back into the finish line's list (play O-29).

## Next
**Slice 10:** `ENGINE-2026-12-26-stack-copies.md`: Strionic Resonator, Wyll's Reversal, Chaos Dragon if it has room.
No Magic question for the user from this slice; two readings are in the slice 10 ruling.

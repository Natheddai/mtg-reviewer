# Review — E9a (engine PR 33, head `930f6dc`): approved

Date: 2026-12-23 · Reviewer: Opus, in parts (rules half, tests half, this combination). Merged as `c4383a6`; CI: the push run on `930f6dc` is green (1408 of 1408 tests, all 1,000 games, 67 min). The pull_request run was cancelled twice at the 120-minute limit; both times its one failure was the leave test's own 180 s limit (225.0 s and 218.3 s; 99.5 s in the green run). `main` was still at the base, so both runs test the same code, and the user accepted the push run for a time-only failure (2026-12-23 21:56 UTC).
Ruling: `ENGINE-2026-12-23-e9a-equip-casting-costs.md`; walkthrough review `ENGINE-2026-12-23-0a5d4c0-e9a-walkthrough-review.md`. Engine 0.3.57, DSL v0.40, D91, PlayerApi 1.13.0. All seven cards built, Excalibur included.
Detail: `notes/e9a-review-rules.md`, `notes/e9a-review-tests.md`.

**In plain terms:** the engine can now play seven more deck cards (Kíli, Bruenor and Excalibur for Dain; Forge Anew and Flawless Maneuver for Frodo; Puresteel Paladin and Cyan for Slow Samurai). They count in the deck lines once the compiler half (C9a) lands.

## Holds up
- The {0} choice comes before targets, and the total is fixed after (601.2b, 601.2c, 601.2f, 602.2b). Two such permanents still give one free equip (118.9a). A granted equip resolves without its source (702.6d, 113.7a).
- Flawless Maneuver: anyone's commander counts; tax, increases and reductions still apply (118.9d, 903.3d). Cyan: one trigger per event, looking back (603.2c, 603.10a). Excalibur: historic by 700.6.
- All six changes from the walkthrough review are in the code. The seven card files validate against the v0.40 schema.
- No existing test was weakened. The `Test_PS15_TargetsRequired` change follows the rules order and is stricter for these cards.
- Orcrist's corrected shape file matches the real card (cost {3}, legendary Equipment, +2/+2, trample, both sentences of the trigger, equip {3}), checked against the stored oracle text.

## Agreed by the user, 2026-12-23 18:33Z
- "The first equip ability you activate each turn" counts equips made before Kíli or Bruenor arrived (INT-55).
- Kíli with Bifur draws one card (603.2d, INT-56).

## Known rules gap, not from this PR
Ward is charged as a cost (D29) instead of being a trigger (702.21a). The user wants it replaced: own engine slice after E9a and E9b, before milestone 3 closes (`REVIEWER_STATUS.md`).

## Findings (none blocks)
All go to the E9b builder: `notes/e9b-carried-from-e9a.md`. F5 goes to the compiler ruling `COMPILER-2026-12-23-c9a-repin-0.3.57.md`.

## Not checked
The two halves were not repeated here. `CheckCard.cs` was not read line by line; the 250 shape-card games were not rerun by the reviewer. CI covers the full suite and all 1,000 games.

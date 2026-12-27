# Engine review — E5a build, PR 19 head `4d709c7` (0.3.44)

**Verdict: approved; merged as `654f832` ("Reviewer approved: ..." title, rule 10).**

## Walkthrough go-ahead (recorded here, one commit per slice)
`5b4af47` (2026-12-18 04:29 UTC): go-ahead, no changes. Q1 settled at level 2: "skip that draw" applies to each of the
draws made by "draw two instead", 0 cards in either order; the order is still asked (616.1) and both orders are tested.
Sources: Island Sanctuary, Wizards ruling 2004-10-04 ("If you get multiple draws or you use a spell or ability during the
draw step to draw extra cards, you can have the replacement effect apply to any one or all of those."); Thought Reflection,
Wizards rulings 2020-08-07 ("If two or more replacement effects would apply to a card-drawing event, the player who's drawing
the card chooses what order to apply them." and "The effects of multiple Thought Reflections are cumulative."); CR 614.5,
616.1. Q2: keep `TestTriggerConditionIgnored` with a test.

## Checked
- CI on `4d709c7`: `ci` pull_request run 50241197311 success (test, dist-check, lint; it tests the merge ref); docs-lint
  success on both events. The `ci` push run 50241190952 was **cancelled at the 45-minute `timeout-minutes`** in the suite
  step, no test failure (the PR run took 34 min). Same on `0fdeb28`, and on main's W1 merge `238e278` (push run cancelled
  at 45 min). Ride-along in E5b below.
- INT-46 quotes both rulings with dates and names `Test_E5a_Draw_Skip_vs_DrawTwo_BothOrders_ZeroCards`, which runs both
  orders, asserts one 616.1 ask, 0 cards, and 1 vs 3 applications.
- Seven `E5a*` tests, each both orders, each ending in `ValidateState` + replay-from-log equality.
- `TestRestore0341` gone from `src`; `TestTriggerConditionIgnored` pinned by a B2 test.
- Fuzz digest 0.3.44 = 0.3.43 byte for byte; gate 1 1183/1183, gate 2 0 warnings; ablations NoRecheck and NoReask
  each fail their named test; capabilities differ only in `engine`; D79 and INT-46 added.
- Own bugs reported (SBA mark on a 616.2 re-ask; HANDOFF O-26 archive line). Both fixed.

## Accepted limits (D79)
Moves a replacement could send onto the battlefield, and 903.9b commander events, keep the one-pass path; a nested step
order inside a substituted event is not staged. Recorded in HANDOFF prose but with no O-n: E5b gives them one.

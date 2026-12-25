# Review: engine PR 54, what a leaving player controls, the monarch, finality counters, sneak (head `ae09a9e`)

**Verdict: the cards are right; two things before the merge (F1, F3).** Date: 2026-12-25. Reviewer: Opus, one fresh session (Duet), which did not build it. Ruling: `ENGINE-2026-12-25-monarch-sneak.md`, rows 0 to 4; row 5 (myriad at a planeswalker) left out first, as the ruling says (O-81). Engine 0.3.77, D111 to D114, PlayerApi **1.32.0**.

**In plain terms:** Crown of Gondor and Leonardo, Sewer Samurai (Slow Samurai) work whole. A card that a leaving player had stolen is now exiled.

## Fix before the merge
**F1. The new words belong in card format v0.47, not v0.46.** STATUS has said since 18:53 UTC that C14 pins 0.3.76, which freezes v0.46. C14a is built on exactly that and is running its last tests. Merged as it is, there would be two different formats called 0.46. The cards and the rules don't change. As done in 0.3.69 (commit `8504795`):
1. `src/schema/card-dsl.v0.46.json`, `contract/card-dsl.v0.46.json` and `contract/schema-diff-v045-v046.json` back to the bytes of `6a98e2c`.
2. v0.47 is new: `Batch15Since = "0.47"`, `SupportedMinor`, `Accepted`, schema, schema-diff 0.46 to 0.47. `Monarch.Since`, `GraveyardStatic.Since` and `SneakField.Since` use it, and all that hangs on them.
3. The two shape files and the texts in `MonarchTests` and `SneakTests` say 0.47. One test: each new word under 0.46 is refused (loader and oracle).
4. `COMPILER_README.md`, `HANDOFF.md` (v0.46 frozen as 0.3.76 shipped it, v0.47 open), `CHANGELOG.md`, D112 to D114, report, `dist/`.
5. All supported cards once more against 0.3.76, stamped 0.45, 0.46 and 0.47.

**F2 (same round, one case):** rule 15, a planeswalker that has gone over to **the attacking player** by the time the creature enters: it enters tapped and doesn't attack. The code does it (`player == State.ActivePlayer` in `JoinAttack`); I took that out and all eleven sneak tests still passed.

**F3. The `suite` job is red: 4 of 1,930 tests fail,** and the reason is in a new test, not in the engine. `MonarchTests.cs` line 111 sets `TestHelpers.AutoOptionalUse` to false and "restores" it to `null`; its value is `true`. Every later test that relies on "yes, use it" then stops at `OptionalEffectRequest`: `OptionalEffectTests.Test_YM_Loader_VersionsConstraintOracleAndCheckCard`, `PayXTests.Test_PayX_Depala_LoadsPassesAndSaysItsText`, `RuleTests_Keywords.Test_702_21_Ward_TriggersAndIsPaidOrCounters`, `UnblockedTests.Test_Vigilantes_LoadsAndSaysItsText`. Shown both ways: alone each passes; with the starting value set to `null` each fails the same way. Fix: keep the old value and put that back, as `Batch6bTests` does. It didn't show in the builder's run because the tests were run in parts: run `MonarchTests` and these four in **one** process before the push.

All other jobs are green, the 1,000 games included: https://github.com/Natheddai/mtg-engine/pull/54/checks.

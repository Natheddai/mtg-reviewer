# Review: housework slice 2, faster tests (engine 63, compiler 37, play 29)

**Verdict: approve.** Heads: engine `4c2cb79`, compiler `25253af`, play `5297e68`. Merged: `08f876c`, `ed97cef`, `c27e431`. Ruling: `ENGINE-2026-12-27-housework-tests.md`.

**Checked**
- All three diffs: CI setup, `Directory.Build.props`, the compiler's test cache and side-by-side mutant runs, play's `games` part. No product code, schema or contract change.
- Head check-runs all success; `ci_warnings.py` 0 new on each. Play's finish line did not rerun on the report commit; it ran on `32a6946`, the same code.
- Against the commits before slice 1 (engine `2ad30d9`, compiler `298f6de`, play `32d2281`): since then only markdown, plus this slice's files. Engine names run by `suite` and `surface`: 2044, identical. Compiler 3250 passed on 3.10 and 3.13, before and after.
- Debug checks, planted again here on `RuleTests_` (71 tests): `Debug.Assert(false)` and an `#if DEBUG` throw in `SubmitDecision` both pass without `MtgKeepDebugChecks` and fail with it (abort; 67 failed).
- The compiler cache is keyed by checker path, command and card-file bytes; non-verdicts are not cached. Byte-stability steps run outside pytest.
- Not rerun here: the builder's other plants, the 1,000-game digests, the 100-game records.

**Open, not from this slice:** no play test catches a bot keeping a seven-land hand.

**Comparison page** (artifact `PjB7j3N6LJLcz511AJF2yw`): needs the corrections listed in the review thread's report; `notes/slice-costs.md` has the figures.

# Hand-off: review of E8a (engine PR 31, head `b87e790`), stopped at the context cap

2026-12-23, first review session. **No verdict yet; nothing merged, no relay, `REVIEWER_STATUS.md` untouched.** The session began at 116k tokens, was at 146k after START, STATUS, the ruling, the PR's file list and the report, and at 168k after the reading below (cap 150k).

## Read and judged (don't read again)
- **The one-line crash fix, `LinkedReturnStep` (`EngineZoneReturns.cs`): the line is sound; no walkthrough needed.** The mark is engine memory for one question only: did a state-based pass leave the state it started from (INT-1, 104.4b)? The clear runs only after at least one `ExileLinkEndedEvent`, so the state has moved on and an old mark can't show a repeat. The step runs from the main loop, between events, not during a paused batch. The leave path in `Engine.cs` already clears the same two fields. It changes no order of events and no 616.1 choice. **Its test was not read** (`Test_B6a4_LinkedReturn_AfterSba_TwoEntryReplacements`, `Batch6a4Tests.cs`): check that it runs both orders, `ValidateState` and replay.
- **Bifur's count, `EffectHooks.ExtraTriggers`:** one more per matching static, never compounding; only a permanent counts; "you" is Bifur's derived controller (603.2d). `QueueTrigger` skips delayed and reflexive triggers, and inside a simultaneous event waits for the group to close.
- **Ward charged twice, `WardPayment`:** right. Ward is a triggered ability (702.21a), so 603.2d applies. The target options and the payment both use it. The player view still reads the single cost: does not block; carry "show `WardPayment` in `PermanentView.Ward`" to the next engine ruling, because bots and the screen would show a wrong price.
- **Also read, no finding:** `Cards.cs`, `Costs.cs`, `Effects.cs` (enchanted-or-equipped tokens, condition `enduringStory`, gated rule statics), `Engine.cs` (story check before a move's own triggers, 702.195c; land plays, 305.2; flash permission), and `EngineActivated.cs` as far as the sacrifice-N payment (N questions of one permanent, then one group).

## Left
1. Engine: `EngineE8a.cs` first (`CheckStory`, `QueueExtra`, `HasLandPlayLeft`, `CastAsThoughFlash`), then the diffs of `EngineWatchers`, `EngineCastLimits`, `EngineLists`, `Events`, `State`, `PlayerApi`, and the end of `EngineActivated` (from `RunAbilityEffect`'s list of effects on).
2. Check there: every reflexive trigger passes `reflexive: true` (one call site seen, the attach one in `Engine.cs`); extra copies choose their own targets (603.3d); plain tokens reach `CheckStory` through `DetectWatchers`.
3. DSL: `Dsl`, `DslV06`, `DslV06Tables`, `Describe`; checker: `CheckCard`, `CheckCardHelpers` (F4 and F1).
4. Random-game pool, `FuzzTests.cs`: is the played check real (fails at 0, counts cast or entered)? The digest comparison is only the builder's report so far; it was measured before the crash fix, so ask whether the fix can change old games (it only turns a throw into a question).
5. Tests: `BatchE8aRowTests`, `BatchE8aTests` against the ruling's list.
6. CI on `b87e790`: lint and dist-check green, both `test` runs still going at the last look. Then merge and the last step (review file, relay 0.3.55, STATUS, slice cost marked "300k", compiler ruling C8d).

## For E8b's finisher (so far)
- `QueueTrigger` gained `reflexive` and `lookBack`: E8b's own "when you do" triggers must pass `reflexive: true`, or Bifur doubles them (603.2d).
- `WardOf` now reads `WardPayment`; keep it if E8b's payment work touches ward.
- A sacrifice count above 1 must be the ability's only cost.

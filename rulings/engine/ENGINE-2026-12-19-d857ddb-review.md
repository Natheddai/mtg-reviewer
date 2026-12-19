# Engine review — E6a part 3, PR 24 head `d857ddb` (0.3.49, DSL v0.33, PlayerApi 1.8.0), merged `45c929c`

**Verdict: approved and merged (merge commit `45c929c`, tree equal to the head).** Reviewer model: Opus, as the ruling names. Full read of `EngineZoneReturns.cs` and the state, event, activation, cast and main-loop changes; T1 read of the checker/manifest/schema diff (CI's contract freshness and dist-check are the evidence there).

CI on `d857ddb`: both runs' `test` jobs success (https://github.com/Natheddai/mtg-engine/actions/runs/50440876242, https://github.com/Natheddai/mtg-engine/actions/runs/50440854620), `dist-check` success, `lint` success. The builder's gate 1: 1239 passed (13 new `Batch6a3Tests`).

## Checked against the ruling and the CR
- **New object (400.7):** blink and returns are routed moves (I5, I6) of the exiled card's new id, found from the logged `ObjectMovedZoneEvent` (old → new id); summoning sick (302.6), counters gone, enters once (603.6a). Tokens never return (111.8; `StillExiledCard`), copies cease to exist (I17). Two Cloudshifts on one creature: the second fizzles (608.2b). Matches.
- **Under whose control:** one `under` parameter (you / owner), default owner for "until" returns (610.3c). Cloudshift "you", Eerie Interlude and Banishing Light owner. Matches.
- **Linked exile (610.3, 610.3b):** `ExileLinkCreatedEvent`/`ExileLinkEndedEvent` fold into `GameState.ExileLinks` (I3, I4), nothing on an object (I10), one watcher `LinkedReturnStep` (I22), replayed from the log (tests assert replay equality). Banishing Light gone before its trigger resolves → nothing exiled, also when it left and came back as a new object (400.7). Exiled card moved away → nothing returns.
- **Delayed return (603.7a-b):** created at resolution in the delayed-trigger store (I7), "the next end step" moves to next turn when cast during or after the end step, returns the link's cards by their new ids. Zero-target Eerie Interlude still creates it and fires harmlessly.
- **Any number of targets (601.2c, 115.1d, 115.3, 608.2b):** `Min`/`Max` on `TargetSelectionRequest`, zero allowed, duplicates refused, fizzles only when it had targets and all are illegal.
- **Graveyard targets and graveyard abilities (115.1, 113.6, 602.2):** rechecked at resolution; the self-return checks the source is still that card in its owner's graveyard (400.7). 616.1 both orders on a graveyard return (I18) tested.
- **Sacrifice-a-[selector] cost (701.21a, 601.2h via 602.2b):** a choice only when there is more than one candidate; paid as a routed cost step. Refused inside a mana ability: the builder found the loader accepting it with the cost unpaid and fixed it before committing. Correct call (no silent no-op); R-7 stays open for costs mid-payment.
- **Shapes vs Oracle:** Ironsoul Enforcer, Eerie Interlude, Banishing Light, Forge Anew and Cloudshift checked against the compiler's oracle files: the shapes say what the cards say. Forge Anew stays refused (only its entry trigger fits; O-54): honest.
- **Ablation (made in the code by the reviewer):** replaced the 610.3b source check in `TryRunZoneReturn` with `true` and ran `only Batch6a3`: `12 passed, 1 failed` (`Test_B6a3_Banish_LeavesBeforeTrigger_NothingExiled`: "the same creature is still there: nothing exiled"); restored: `13 passed, 0 failed`.
- **Fuzz digest:** byte-identical to 0.3.48 (no batch card in the pool), as the ruling expected.
- **Generality:** blink, linked exile, delayed return and graveyard return are general DSL parameters read by one watcher or the delayed-trigger store; no per-card code (I9).

## Findings (none blocking; carried into `ENGINE-2026-12-19-batch6a-part4.md`)
- **F1 (610.3d):** `LinkedReturnStep` ends one link per main-loop pass, so two Banishing Lights destroyed by one wrath return their cards in two batches, not simultaneously. Same result in today's cards except for "enters" effects that count other entering objects.
- **F2 (simultaneous exile, 603.10a):** the blink exile of several targets runs `ContinueMoves` without a batch, so the moves are one after another; leaves-the-battlefield abilities of the exiled creatures would not see each other leave. The returns are batched correctly.
- **F3 (citations):** comments cite 610.3c for "source already left" (it is 610.3b for a trigger, 610.3a for a spell/activated ability; 610.3c is owner's control), and the report/D84 call "immediately" 610.3a (it is 610.3). Comment fix only.
- **O-53 (declared approximation):** the linked return runs at the main loop's next pass, after the event that moved the source finishes, before SBAs and any priority; 610.3 says "immediately after". Accepted as declared (D84): it differs only when the rest of the same resolution looks at the battlefield.
- Returned Auras keep today's behaviour (O-1, O-47), as the ruling asked.
- Play: a re-pin must answer `TargetSelectionRequest.Min`/`Max` (including zero targets), the "sacrifice" cost choice, and see graveyard activations in `Available` (PlayerApi 1.8.0, additive). Re-pin by START §10.4, not now.

## Relay
`relay/engine-contract-0.3.49/` (the whole `contract/` tree at the merge commit, capabilities renamed `capabilities-0.3.49.json`) and `relay/engine-checkcard-0.3.49/` (byte-for-byte from `dist/`, sums checked). Compiler still pins 0.3.46; the 0.3.48 folders are deleted.

## Next
`ENGINE-2026-12-19-batch6a-part4.md` (E6a-4, scry, Opus builder, Opus reviewer). Then E6b.

# Engine review — E6a part 4, PR 25 head `3dc2b03` (code `7e440ac`; 0.3.50, DSL v0.34, PlayerApi 1.9.0)

**Verdict: approved and merged (`4d54f60`).** Reviewer model: Opus, as the ruling names. Full read of `EngineScry.cs`, the scry event, request/response, applier, preview and player-surface changes, and the F1/F2/F3 changes in `EngineZoneReturns.cs`; T1 read of the loader, checker, manifest and schema diff (CI's contract freshness and dist-check are the evidence there).

CI on `3dc2b03`: both runs' `test` jobs success (https://github.com/Natheddai/mtg-engine/actions/runs/50467751282, https://github.com/Natheddai/mtg-engine/actions/runs/50467733812), `dist-check` success, `lint` success. The builder's gate 1: 1248 passed (9 new `Batch6a4Tests`). Merged `4d54f60` (merge commit, tree equal to the head).

## Checked against the ruling and the CR
- **701.22a:** one `ScryRequest` to the scrying seat (cards top first), one `ScryResponse` (Top in order, Bottom in order), one `LibraryScriedEvent` logged (I8). The applier puts Top first, Bottom last and keeps the rest in order; not a zone change, so no move event is needed (I5 holds: the cards stay in the library). Answers are checked against the live library (I15, I18): a card named twice, a card not looked at, a wrong count, another seat, a stale request are rejections.
- **Short library (609.3, 701.22d):** the player looks at all the cards there are; an empty library still logs the scry (701.22d: "even if some or all of those actions were impossible"). The builder states the rule it relies on, as asked.
- **701.22b:** scry 0 makes no request and no event; tested. No "whenever you scry" trigger added (701.22d), as ruled.
- **701.22c:** scry by another player or several at once is refused in the checker by name.
- **Hidden information (I24, P2):** the request goes to seat 0 only; seat 1's view, pending state and card facts are equal to a fork with the hidden cards permuted, before and after the answer. A combat preview leaves a scry trigger out (flag `LeftOutHidden`) and answers the same when hidden cards differ; a preview of a resolving spell answers "all on top" and reveals nothing.
- **800.4a:** a player leaving keeps the scrier's request open (leave script).
- **F1 (610.3d):** every link ended at one watcher pass returns its cards in one move batch. **F2 (603.10a):** a blink of several targets is one trigger group, closed after the moves. **F3:** citations fixed (610.3b for a trigger whose source left; 610.3 for "immediately").
- **Shapes vs Oracle:** Imperial Oath ("Create three 2/2 white Samurai creature tokens with vigilance. Scry 3.") matches its shape file. Loran's Escape refused for its until-end-of-turn grant, not for scry: honest, goes to E6b. Path of Ancestry not built, true reason given (O-55).
- **Own bug found and reported:** a spell list starting with `createToken` registered its token twice. Fixed in the slice, reported, no earlier card had the shape. Correct handling.
- **Ablation (made in the code by the reviewer):** forced `LinkedReturnStep` to end one link per pass and ran `only B6a4`: `8 passed, 1 failed` (`Test_B6a4_F1_TwoLinksOneEvent_ReturnTogether`: "one simultaneous return: both links ended, then the two moves together (610.3d)"). The builder's three ablations each fail their test as reported.
- **Fuzz digest:** byte-identical to 0.3.49 (no batch card in the pool), as the ruling expected.
- **Generality:** `scry` is a general effect node (spell lists, triggered lists, a trigger's one effect), count may be computed; no per-card code (I9). 224 pool cards use scry.

## Findings (none blocking; carried into `ENGINE-2026-12-19-batch6b.md`)
- **G1:** `computedSlots.scry` advertises a computed count, and the generic 608.2h substitution covers it, but no test pins it. Add one in E6b.
- **G2 (F1 reading):** the watcher returns together every link ended since its last pass. That equals 610.3d when the sources left in one event; two sources leaving by two separate events inside one resolution would also return together. Part of the declared approximation O-53 (D84); no card in the pool shows the difference.
- **G3 (report):** the report leaves out START §9's CI link, corpus line, deck line and "Magic scenarios to check". E6b's ruling asks for them. Scenarios for this slice, from the tests:
  - You cast Imperial Oath with 10 cards in your library: you get three 2/2 Samurai with vigilance, then look at your top 3. You put one back and two on the bottom; the one you kept is your next draw and the other two are the last two cards, in the order you chose.
  - You cast it with 2 cards left in your library: you look at both (scry as much as you can). With an empty library the scry still counts as having happened.
  - Two Banishing Lights, each holding a creature, are destroyed by one wrath: both creatures come back at the same time.
- Play: a re-pin must answer `ScryRequest` with every card exactly once (PlayerApi 1.9.0, `PLAYER_API.md` §4g). Re-pin by START §10.4 (P6), not now.

## Relay
`relay/engine-contract-0.3.50/` (the whole `contract/` tree at the merge commit, capabilities renamed `capabilities-0.3.50.json`) and `relay/engine-checkcard-0.3.50/` (byte-for-byte from `dist/`, sums checked). Compiler still pins 0.3.46; the 0.3.49 folders are deleted.

## Next
`ENGINE-2026-12-19-batch6b.md` (E6b, Opus builder, Opus reviewer; walkthrough first). Batch 6a is complete; C6 follows E6b.

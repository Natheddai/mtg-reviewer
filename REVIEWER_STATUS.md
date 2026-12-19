# Reviewer status (State; replaced, not appended) <!-- budget total=10000 preamble=1500 -->

Layout and budgets: START §10.3; CI `state-budget` checks them. Older text: `notes/status-archive.md` (block "2026-12-17 trim" holds this file as it stood at `0fcf1ad`).

**What it's for (user, 2026-11-28):** play a game of Commander against AI bots, and have a bot play the user's decks against other bots to build a dataset that informs upgrades, downgrades and sidegrades (full quote: archive). Milestones: `ROADMAP.md`; every ruling names the item it advances. Milestone 3 plan (active since the go; estimate re-run 2026-12-19): `notes/milestone-3-plan.md`.

**Goal (user, 2026-11-27): a universal Commander rules engine that plays any card, because nothing is hard-coded.** The four decks order the work, never the scope; every mechanic is built as the general rule. Work order: `notes/universal-build-order.md`; the engine's block map is its `docs/BLOCK_MAP.md`. Special cases to generalise when next touched: `eachCreatureOpponentsControl`, `targetArtifactOrCreatureYouControl`, `firstMainPhase` (detail: archive).

## This week <!-- budget 1000 -->
Credit: START §10. Week 2026-12-16 (Wednesday evening reset) to 12-23. Target, in order (drop from the bottom if more than half the credit is gone with less than half done):
1. Card batch 3, compiler half: merged 2026-12-17 (PR 13).
2. Engine combat preview, 1.5.0: merged 2026-12-17 (PR 16).
3. Play bot v1 (PRs 13–15): **784/1000, seeds 5000–5999. Milestone 2 passed** (user's audit, 2026-12-17).
4. Batch 4: engine `af50d1e`, compiler `1f40293` (14 of 17), 2026-12-18.
5. Batch 5: compiler PR 15 `20000a5`; E6a parts 1–4, engine PRs 22–25 (last `4d54f60`, 0.3.50). Batch 6a done.
Week lines:
- to 2026-12-19: 16 builder PRs merged (engine 8, compiler 4, Play 4); usage not reported yet; milestone 3: about 18 slices left (12–24).
- to 2026-12-16: 31 builder PRs merged (engine 12, compiler 9, Play 10); credit all gone in under three days (about $22 per slice); Dain 16→32, Frodo 14→32, Samurai 15→25, Vrondiss 17→26.

## Heads and open rulings <!-- budget 2600 -->
Last merges and every reviewer PR up to 64: archive. Standing process (branches, PRs, the review thread merges, one review per batch, no builds to the user's PC until asked, .NET 10): START §2–§3 and archive.

| Repo | Head reviewed (on main) | Pins | Open ruling |
|---|---|---|---|
| Engine | PR 25 `4d54f60` E6a part 4 (scry), 0.3.50, DSL v0.34, PlayerApi 1.9.0 (`ENGINE-2026-12-19-7e440ac-review.md`, Opus; G1–G3 carried); PR 24 `45c929c` E6a-3 | relay `engine-contract-0.3.46/`+`0.3.50/`, `engine-checkcard-0.3.46/`+`0.3.50/` | `ENGINE-2026-12-19-batch6b.md` (E6b, Opus): walkthrough PR 26 approved and merged (`ENGINE-2026-12-19-61333c5-walkthrough-review.md`: Q1 build Hammer's `compare`, 608.2h LKI; Q2 D86; G1–G3); build next. Carried: G1, O-40, O-21, L2, O-52 (Mask), O-53 (D84), O-54 (Forge Anew), O-55 (Path of Ancestry: mana-spent trigger + shares-type selector); asks `notes/engine-asks-batch5.md`. |
| Compiler | PR 16 `725ad3a` (merged `32e978b`), C-status card-status.tsv (`COMPILER-2026-12-18-725ad3a-review.md`); PR 15 `20000a5` batch 5 | engine 0.3.46, DSL 0.30; relay `compiler-card-status-725ad3a/` | none; next compiler ruling orders long-tail batches by the status file. |
| Play | PR 16 `ec03bd5`, play 0.2.3 (`PLAY-2026-12-17-11542ae-review.md`: judging seeds only on PR open; 784/1000 repeated exactly), bot-v1 1.1.0 | engine 0.3.41, decks `cfe9a2f` | none. Next Play slice P6 (milestone 3 plan) |

## Next 3 slices <!-- budget 1900 -->
Standing rule: START §10.8.
Milestone 3 go: 2026-12-17 20:28 UTC.
The coordinator starts each thread on its ruling's model; none named: ask the user (`notes/claude-code-briefs.md`). No PR open: write the next ruling.
1. **E6b, engine batch 6b** (Opus: layers + schema; review Opus). `ENGINE-2026-12-19-batch6b.md`, walkthrough ok (`…61333c5-walkthrough-review`), build. Goal: until-end-of-turn spells, dice tables.
2. **Compiler long-tail ordering** (Sonnet; milestone 5, only when the compiler is idle): precon cards first, then mechanic buckets minus `card-status.tsv` passes. Ruling to write.
3. **C6, compiler batch 6** (Sonnet; review Sonnet): re-pin to E6b's engine; ruling after E6b merges

Reviewer IDs R-n; builders keep O-n in their `HANDOFF.md` (engine items worth knowing, reviewer notes (a)–(c): archive).
- R-3: Auras parked (walkthrough reviewed and sound; milestone 3, engine O-21).
- R-4: closed 2026-12-12 (D71, engine 0.3.38).
- R-5: compiler verdicts checked against the engine: (a) done in compiler CI; (b) first piece done (engine CI checks the four decks); the rest waits for milestone 5.
- R-6 and other doc fixes, parked: folded into whichever batch next edits each file (`notes/parked-r6-r7-r8.md`).
- R-7: mana abilities during casting: {T}-only (0.3.34), untargeted (0.3.36), sacrifice-self (0.3.40) done; still open: other costs mid-payment, convoke/improvise/delve, "spend as though" (`notes/parked-r6-r7-r8.md`).
- R-8 (parked): scenario files in card names (`notes/parked-r6-r7-r8.md`).
- R-9 (parked): prompts say what the choice does in plain words; rule after the card-text base (archive).
- R-11 (parked): no upper limit on card-file numbers; reopen before any feature loads card files from outside the compiler (archive).
Interpretations: engine `docs/cr/INTERPRETATIONS.md`. Tooling: `notes/reviewer-tooling.md`.

## Coverage <!-- budget 700 -->
Compiler `78931d3`, engine pin 0.3.46 (engine now 0.3.48; compiler re-pin not yet ordered): **Dain 45/79, Frodo 42/76, Slow Samurai 34/73, Vrondiss 36/77**. Corpus: all Commander-legal **2998/32502**, precon 110/652, own 139/280. Detail: archive.

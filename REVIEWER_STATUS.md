# Reviewer status (State; replaced, not appended) <!-- budget total=10000 preamble=1500 -->

Layout and budgets: START §10.3; CI `state-budget` checks them. Older text: `notes/status-archive.md` (block "2026-12-17 trim" holds this file as it stood at `0fcf1ad`).

**What it's for (user, 2026-11-28):** play a game of Commander against AI bots, and have a bot play the user's decks against other bots to build a dataset that informs upgrades, downgrades and sidegrades (full quote: archive). Milestones: `ROADMAP.md`; every ruling names the item it advances. Milestone 3 plan (draft, inactive until the user's go): `notes/milestone-3-plan.md`.

**Goal (user, 2026-11-27): a universal Commander rules engine that plays any card, because nothing is hard-coded.** The four decks order the work, never the scope; every mechanic is built as the general rule. Work order: `notes/universal-build-order.md`; the engine's block map is its `docs/BLOCK_MAP.md`. Special cases to generalise when next touched: `eachCreatureOpponentsControl`, `targetArtifactOrCreatureYouControl`, `firstMainPhase` (detail: archive).

## This week <!-- budget 1000 -->
Credit rules: START §10. Week from 2026-12-16 (reset, Wednesday evening, the user's time) to 2026-12-23. Target, in order (drop from the bottom if more than half the credit is gone with less than half done):
1. Card batch 3, compiler half: merged 2026-12-17 (PR 13).
2. Engine combat preview, PlayerApi 1.5.0: merged 2026-12-17 (PR 16).
3. Play bot v1 2a, 2b, Vrondiss slice (PRs 13–15): **784/1000 on seeds 5000–5999, run once. Milestone 2 passed** (user's audit, 2026-12-17).
4. Card batch 4, engine half: walkthrough approved 2026-12-17, building.
Usage this week: (user gives the %). Models: on Duet every thread runs on Opus; rulings name no model (START §10.1, user, 2026-12-17). Week lines:
- to 2026-12-16: 31 builder PRs merged (engine 12, compiler 9, Play 10, some process only); credit: all of it in under three days (Second Opinion, about $22 per finished slice); deck lines about Dain 16→32, Frodo 14→32, Samurai 15→25, Vrondiss 17→26.

## Heads and open rulings <!-- budget 2600 -->
Last merges and every reviewer PR up to 64: archive. Standing process (branches, PRs, the review thread merges, one review per batch, no builds to the user's PC until asked, .NET 10): START §2–§3 and archive.

| Repo | Head reviewed (on main) | Pins | Open ruling |
|---|---|---|---|
| Engine | PR 16 `6d17f19`, 0.3.41, DSL v0.27, PlayerApi 1.5.0 (`ENGINE-2026-12-17-7535d35-review.md`: combat preview) | — | E4 `ENGINE-2026-12-17-batch4.md`, PR 17: walkthrough approved with seven changes (`ENGINE-2026-12-17-dc162a4-walkthrough-review.md`); building 0.3.42, schema v0.28, PlayerApi 1.6.0. Reaver Cleaver to E5, Lorehold Archivist to E8. Still carried: F1, O-40, O-21, L2, O-50 (full list: archive) |
| Compiler | PR 13 `cfe9a2f`, batch 3 (`COMPILER-2026-12-17-b447396-review.md`) | engine 0.3.38, DSL 0.27; decks relayed: `relay/compiler-decks-cfe9a2f/` | none; batch 4's compiler half waits for its engine half (milestone 3, after the user's go). Engine findings from PR 13: Mox Jasper activateIf fails the checker smoke run; Sun-Spider extra main phase (`GoToMainFor`) C4 re-vendors `relay/state-budget/` (line-start IDs). |
| Play | PR 16 `ec03bd5`, play 0.2.3 (`PLAY-2026-12-17-11542ae-review.md`: judging seeds only on PR open; 784/1000 repeated exactly), bot-v1 1.1.0 | engine 0.3.41, decks `cfe9a2f` | none. Next Play slice P6 (milestone 3 plan) |

## Next 3 slices <!-- budget 1900 -->
Standing rule: START §10.8 (each has a ruling before a builder is free; stops at a milestone).
Milestone 3 go: user, 2026-12-17 20:28 UTC. Play PR 16 (finish line on open) merged `ec03bd5`.
1. **E4, engine batch 4** (`ENGINE-2026-12-17-batch4.md`, PR 17; walkthrough approved, building). Goal: 17 cards: damage replacement, attack and cast limits.
2. **C4, compiler batch 4** (ruling after E4 merges). Goal: re-pin; batch-4 cards compile as supported.
3. **W1, engine warnings cleanup** (`ENGINE-2026-12-18-warnings-cleanup.md`; user, 2026-12-18; after E4 merges, beside C4). Goal: 0 build warnings, behaviour byte-identical.
Then E5 (computed amounts, O-27; adds The Reaver Cleaver).

Reviewer IDs R-n; builders keep their own O-n in their `HANDOFF.md` (engine items worth knowing, reviewer notes (a)–(c): archive).
- R-3: Auras parked (walkthrough reviewed and sound; milestone 3, engine O-21).
- R-4: closed 2026-12-12 (D71, engine 0.3.38).
- R-5: compiler verdicts checked against the engine: (a) done in compiler CI; (b) first piece done (engine CI checks the four decks); the rest waits for milestone 5.
- R-6 and other doc fixes, parked: folded into whichever batch next edits each file (`notes/parked-r6-r7-r8.md`).
- R-7: mana abilities during casting: {T}-only (0.3.34), untargeted (0.3.36), sacrifice-self (0.3.40) done; still open: other costs mid-payment, convoke/improvise/delve, "spend as though" (`notes/parked-r6-r7-r8.md`).
- R-8 (parked): scenario files in card names (`notes/parked-r6-r7-r8.md`).
- R-9 (parked): prompts say what the choice does in plain words; rule after the card-text base (archive).
- R-11 (parked): no upper limit on card-file numbers; reopen before any feature loads card files from outside the compiler (archive).
Interpretations: the engine's `docs/cr/INTERPRETATIONS.md`. Tooling: `notes/reviewer-tooling.md`.

## Coverage <!-- budget 700 -->
Compiler `cfe9a2f`, engine pin 0.3.38: **Dain 40/79, Frodo 33/76, Slow Samurai 27/73, Vrondiss 30/77**. Corpus: all Commander-legal **2899/32502**, precon 102/652, own 115/280. Detail: archive.

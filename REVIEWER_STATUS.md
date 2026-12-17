# Reviewer status (State; replaced, not appended) <!-- budget total=10000 preamble=1500 -->

Layout and budgets: START §10.3; CI `state-budget` checks them. Older text: `notes/status-archive.md` (block "2026-12-17 trim" holds this file as it stood at `0fcf1ad`).

**What it's for (user, 2026-11-28):** play a game of Commander against AI bots, and have a bot play the user's decks against other bots to build a dataset that informs upgrades, downgrades and sidegrades (full quote: archive). Milestones: `ROADMAP.md`; every ruling names the item it advances. Milestone 3 plan (draft, inactive until the user's go): `notes/milestone-3-plan.md`.

**Goal (user, 2026-11-27): a universal Commander rules engine that plays any card, because nothing is hard-coded.** The four decks order the work, never the scope; every mechanic is built as the general rule. Work order: `notes/universal-build-order.md`; the engine's block map is its `docs/BLOCK_MAP.md`. Special cases to generalise when next touched: `eachCreatureOpponentsControl`, `targetArtifactOrCreatureYouControl`, `firstMainPhase` (detail: archive).

## This week <!-- budget 1000 -->
Credit rules: START §10. Week from 2026-12-16 (reset, Wednesday evening, the user's time) to 2026-12-23. Target, in order (drop from the bottom if more than half the credit is gone with less than half done):
1. Card batch 3, compiler half (Sonnet): merged 2026-12-17 (PR 13).
2. Engine combat preview, PlayerApi 1.5.0 (Opus): merged 2026-12-17 (PR 16).
3. Play bot v1 2a, 2b, Vrondiss slice (PRs 13–15): **784/1000 on seeds 5000–5999, run once. Milestone 2 passed** (user's audit, 2026-12-17).
4. Card batch 4, engine half (Opus: damage replacement).
Usage this week: (user gives the %). All builder threads ran on Opus; the user tells Sonnet threads "use Sonnet" (2026-12-17). Week lines:
- to 2026-12-16: 31 builder PRs merged (engine 12, compiler 9, Play 10, some process only); credit: all of it in under three days (Second Opinion, about $22 per finished slice); deck lines about Dain 16→32, Frodo 14→32, Samurai 15→25, Vrondiss 17→26.

## Heads and open rulings <!-- budget 2600 -->
Last merges and every reviewer PR up to 64: archive. Standing process (branches, PRs, the review thread merges, one review per batch, no builds to the user's PC until asked, .NET 10): START §2–§3 and archive.

| Repo | Head reviewed (on main) | Pins | Open ruling (models: START §10.1) |
|---|---|---|---|
| Engine | PR 16 `6d17f19`, 0.3.41, DSL v0.27, PlayerApi 1.5.0 (`ENGINE-2026-12-17-7535d35-review.md`: combat preview, I24, D67, every "N or more" block minimum) | — | none. Carried into the next engine ruling (E4, on the user's go; `notes/milestone-3-plan.md`): O-26 616.1f for non-entry events (in E4's walkthrough; E4's ruling says whether O-13 is in or out); re-vendor `relay/state-budget/` (line-start IDs); F1 preview fast path; O-40 ten poison; Play O-8 rest, O-21, O-23 (equip loop); compiler: Mox Jasper activateIf in the checker, Sun-Spider extra main phase; L2 (Fíli and Kíli); card-text N1, N2; Treasure N4–N6; O-50 (full list: archive) |
| Compiler | PR 13 `cfe9a2f`, batch 3 (`COMPILER-2026-12-17-b447396-review.md`) | engine 0.3.38, DSL 0.27; decks relayed: `relay/compiler-decks-cfe9a2f/` | none; batch 4's compiler half waits for its engine half (milestone 3, after the user's go). Engine findings from PR 13: Mox Jasper activateIf fails the checker smoke run; Sun-Spider extra main phase (`GoToMainFor`) C4 re-vendors `relay/state-budget/` (line-start IDs). |
| Play | PR 15 `a395c79`, play 0.2.2, bot-v1 1.1.0, profile default@1.1.0 (`PLAY-2026-12-17-51eea98-review.md`: the Vrondiss seat, three general combat rules) | engine 0.3.41, decks `cfe9a2f` | none. Finish line met on fresh seeds 5000–5999, run once: 784/1000 (95% 75.7–80.8%); Vrondiss 61.2%. Milestone 2 done on the reviewer's side; the user runs an audit before milestone 3 |

## Next 3 slices <!-- budget 1900 -->
Standing rule: START §10.8 (each has a ruling before a builder is free; stops at a milestone).
Milestone 3 go: user, 2026-12-17 20:28 UTC. A thread on another model than its slice's is named to the user.
1. **Play: finish line on PR open only, state-budget re-vendor** (**Sonnet**; `PLAY-2026-12-17-finish-line-opened.md`). Goal: judging seeds run only on PR open; 784/1000 exactly.
2. **E4, engine batch 4** (**Opus**; `ENGINE-2026-12-17-batch4.md`; walkthrough first). Goal: 19 cards (damage replacement, attack and cast limits); O-26 in, O-13 out.
3. **C4, compiler batch 4** (**Sonnet**; ruling after E4 merges). Goal: re-pin; batch-4 cards compile as supported.
Then E5 (**Opus**, computed amounts, O-27), per the plan.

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

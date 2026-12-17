# Reviewer status (State; replaced, not appended) <!-- budget total=10000 preamble=1500 -->

Layout and budgets: START §10.3; CI `state-budget` checks them. Older text: `notes/status-archive.md` (block "2026-12-17 trim" holds this file as it stood at `0fcf1ad`).

**What it's for (user, 2026-11-28):** play a game of Commander against AI bots, and have a bot play the user's decks against other bots to build a dataset that informs upgrades, downgrades and sidegrades (full quote: archive). Milestones: `ROADMAP.md`; every ruling names the item it advances.

**Goal (user, 2026-11-27): a universal Commander rules engine that plays any card, because nothing is hard-coded.** The four decks order the work, never the scope; every mechanic is built as the general rule. Work order: `notes/universal-build-order.md`; the engine's block map is its `docs/BLOCK_MAP.md`. Special cases to generalise when next touched: `eachCreatureOpponentsControl`, `targetArtifactOrCreatureYouControl`, `firstMainPhase` (detail: archive).

## This week <!-- budget 1000 -->
Credit rules: START §10. Week from 2026-12-16 (reset, Wednesday evening, the user's time) to 2026-12-23. Target, in order (drop from the bottom if more than half the credit is gone with less than half done):
1. Card batch 3, compiler half (Sonnet): merged 2026-12-17 (PR 13).
2. Engine combat preview, PlayerApi 1.5.0 (Opus).
3. Play part B with bot v1 step 2a now (user, 2026-12-17: start the next bot), reviewed after 2a (user, 2026-12-17); 2b, a later PR, after item 2 (Sonnet).
4. Card batch 4, engine half (Opus: damage replacement).
Midweek usage: (user to report). Week lines:
- to 2026-12-16: 31 builder PRs merged (engine 12, compiler 9, Play 10, some process only); credit: all of it in under three days (Second Opinion, about $22 per finished slice); deck lines about Dain 16→32, Frodo 14→32, Samurai 15→25, Vrondiss 17→26.

## Heads and open rulings <!-- budget 2600 -->
Last merges and every reviewer PR up to 64: archive. Standing process (branches, PRs, the review thread merges, one review per batch, no builds to the user's PC until asked, .NET 10): START §2–§3 and archive.

| Repo | Head reviewed (on main) | Pins | Open ruling (models: START §10.1) |
|---|---|---|---|
| Engine | PR 15 `4544929`, 0.3.40, DSL v0.27, PlayerApi 1.4.0 (`ENGINE-2026-12-12-a1ce72f-review.md`: Treasure pays while casting, refusals, cancel) | — | none. Carried into the next engine ruling that fits: Play O-8 (mana-ability flag), O-21 (search found nothing, with O-12a); batch 3 review L1 (O-48 menace), L2 (restricted mana, Fíli and Kíli); card-text N1, N2; Treasure N4–N6; engine O-50 (full list: archive) |
| Compiler | PR 13 `cfe9a2f`, batch 3 (`COMPILER-2026-12-17-b447396-review.md`) | engine 0.3.38, DSL 0.27; decks relayed: `relay/compiler-decks-cfe9a2f/` | none; batch 4's compiler half waits for its engine half (milestone 3, after the user's go). Engine findings from PR 13: Mox Jasper activateIf fails the checker smoke run; Sun-Spider extra main phase (`GoToMainFor`) |
| Play | PR 12 `18001a7`, play 0.1.11 (`PLAY-2026-12-12-cc4c06b-review.md`) | engine 0.3.39, decks `87975a7` | `PLAY-2026-12-12-repin-0.3.39.md` part B (play 0.1.12 on 0.3.40), builder started 2026-12-12, paused on a usage wait until 2026-12-17, nothing pushed to mtg-play yet; stops at its open PR (Next 3); `PLAY-2026-12-05-bot-v1-step2.md` waits for the combat preview |

## Next 3 slices <!-- budget 1900 -->
Standing rule: START §10.8 (user, 2026-12-17). Each has a ruling on `main` before a builder is free for it; the list stops at the next milestone's finish, and work stops there for the user.
1. **Play: part B + bot v1 step 2a** (Sonnet; `PLAY-2026-12-17-bot-v1-step2a.md`). Goal: bot v1 plays everything but combat, reviewed after 2a. Milestone 2.
2. **Play: bot v1 step 2b** (Sonnet; `PLAY-2026-12-05-bot-v1-step2.md`, the combat part left after 2a; starts when item 3 merges; re-pin to engine 0.3.41 and decks `compiler-decks-cfe9a2f`). Goal: bot v1 attacks and blocks with the combat preview and meets the 1,000-game finish line. Finishes milestone 2.
3. **Engine: combat preview, PlayerApi 1.5.0** (Opus; `ENGINE-2026-12-17-combat-preview.md`: walkthrough update first, then the build; with asks 1, 2, 4, menace O-48 and O-39; engine 0.3.41). PR 16: walkthrough go-ahead with 3 changes (`ENGINE-2026-12-17-66f51e1-walkthrough-review.md`); build next, then one build review. Goal: the engine answers "what happens if these attack and those block" on a copied state, with the engine's state-budget and skills rulings. Milestone 2.
Item 2 finishes milestone 2: **stop there for the user.** The compiler builder is free until then (batch 4 needs its engine half first). After the user's go: batches 4–6 (milestone 3; batch 4 engine half on Opus). Relay housekeeping: `engine-player-0.3.39` goes when item 1 merges; `compiler-decks-87975a7` when Play re-pins in item 2. No zip until the user asks. Earlier wording: archive.

## Open items <!-- budget 2000 -->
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

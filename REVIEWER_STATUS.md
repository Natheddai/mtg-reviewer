# Reviewer status (State; replaced, not appended) <!-- budget total=10000 preamble=1500 -->

Layout and budgets: START §10.3; CI `state-budget` checks them. Older text: `notes/status-archive.md` (block "2026-12-17 trim" holds this file as it stood at `0fcf1ad`).

**What it's for (user, 2026-11-28):** play a game of Commander against AI bots, and have a bot play the user's decks against other bots to build a dataset that informs upgrades, downgrades and sidegrades (full quote: archive). Milestones: `ROADMAP.md`; every ruling names the item it advances.

**Goal (user, 2026-11-27): a universal Commander rules engine that plays any card, because nothing is hard-coded.** The four decks order the work, never the scope; every mechanic is built as the general rule. Work order: `notes/universal-build-order.md`; the engine's block map is its `docs/BLOCK_MAP.md`. Special cases to generalise when next touched: `eachCreatureOpponentsControl`, `targetArtifactOrCreatureYouControl`, `firstMainPhase` (detail: archive).

## Heads and open rulings <!-- budget 2600 -->
Last merges and every reviewer PR up to 64: archive. Standing process (branches, PRs, the review thread merges, one review per batch, no builds to the user's PC until asked, .NET 10): START §2–§3 and archive.

| Repo | Head reviewed (on main) | Pins | Open ruling |
|---|---|---|---|
| Engine | PR 15 `4544929`, 0.3.40, DSL v0.27, PlayerApi 1.4.0 (`ENGINE-2026-12-12-a1ce72f-review.md`: Treasure pays while casting, refusals, cancel) | — | none. Carried into the next engine ruling that fits: Play O-8 (mana-ability flag), O-21 (search found nothing, with O-12a); batch 3 review L1 (O-48 menace), L2 (restricted mana, Fíli and Kíli); card-text N1, N2; Treasure N4–N6; engine O-50 (full list: archive) |
| Compiler | PR 12 `25ce404` (`COMPILER-2026-12-12-72ea56d-review.md`) | engine 0.3.37; decks relayed: `relay/compiler-decks-87975a7/` | none; batch 3's compiler ruling is next |
| Play | PR 12 `18001a7`, play 0.1.11 (`PLAY-2026-12-12-cc4c06b-review.md`) | engine 0.3.39, decks `87975a7` | `PLAY-2026-12-12-repin-0.3.39.md` part B (play 0.1.12 on 0.3.40), ready to start; `PLAY-2026-12-05-bot-v1-step2.md` waits for the combat preview |

## Next <!-- budget 1900 -->
The card push: `notes/card-push-plan.md`, six engine batches. Batches 1 and 2 done; batch 3's engine half done.
1. Play re-pin part B (play 0.1.12, engine 0.3.40): `PLAY-2026-12-12-repin-0.3.39.md` §6 plus `ENGINE-2026-12-12-a1ce72f-review.md` "For Play part B".
2. Card batch 3, compiler half: re-pin to 0.3.38 or later and the batch 3 patterns. Target 15 of 16 deck cards.
3. Batches 4–6 the same way.
4. Engine `PlayerApi` combat preview (1.5.0; `ENGINE-2026-12-05-c00d5f5.md`, D67): unblocks bot v1 step 2.
5. Play after part B: bot v1 step 2 after item 4; engine asks carried (exiled card's owner, O-12a, O-8, O-21).
6. Relay housekeeping: keep only the pinned and next `engine-*` folders and the newest `compiler-decks-*`. `engine-player-0.3.39` goes when Play part B merges; the compiler's 0.3.37 folders go with its batch 3 re-pin.
Full text of each item: archive.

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
Compiler `a01f63c`, engine pin 0.3.37: **Dain 32/79, Frodo 32/76, Slow Samurai 25/73, Vrondiss 26/77**; 97 of 277 distinct non-basic deck cards. Corpus: all Commander-legal **2675/32502**, precon 90/652, own 100/280. Detail: archive.

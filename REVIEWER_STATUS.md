# Reviewer status (State; replaced, not appended) <!-- budget total=6000 preamble=900 -->

Budgets: START §10.3. Older text: `notes/status-archive.md`.

**For (user, 2026-11-28):** play Commander against AI bots, and have a bot play the user's decks against bots to build data for deck changes.
**Goal (user, 2026-11-27): one Commander rules engine that plays any card, nothing hard-coded.** Decks only order the work. Work order: `notes/universal-build-order.md`. Special cases to generalise when next touched: `eachCreatureOpponentsControl`, `targetArtifactOrCreatureYouControl`, `targetArtifactOrCreature`, `firstMainPhase`.
**Current milestone:** 5, ready for friends, may start while 4, housework, stays open (user, 2026-12-28; `ROADMAP.md`). **Bugs the user or friends report come before everything.** Beside it: the Hard bot (`ROADMAP.md`).

## Next <!-- budget 1200 -->
**Duet owns `mtg-engine`** and, until 2027-01-08, `mtg-compiler` (START §7).

- **This project, now:** fix round for `…-05854a1-review.md` (mtg-play PR 41: Stop loses clicks), then its review.
- **Duet, engine** (Opus): (1) `ENGINE-2027-01-01-groups-proliferate-modes.md` (effects on a group, proliferate, scry, modes: up to 286 cards); (2) the rest of group 3: players, graveyard cards, small ones (235; ruling to write); (3) `notes/engine-ask-price-facts.md`.
- **Duet, compiler** (Sonnet): `COMPILER-2027-01-01-effect-lists.md` (about 293 cards, and 23 the compiler can do alone): ready, engine 0.3.96 is in `relay/`; then a re-pin per engine card slice.
- **This project's Play** (order: `ROADMAP.md`): `…-resolve-all.md` (PR 41, not merged), then `…-hard-bot.md` (ready). A build per slice.

Milestone 4's cost goal stays open until three slices per builder (engine, compiler, play) have merged after the housework (engine 6, compiler 3, play 0); then compare with `notes/slice-costs.md`.
**Never touch git history** until the user has made a fresh zip backup and said go. It is the last cleanup step; goal and conditions: `ROADMAP.md`, milestone 4.
**Never run both systems on one repo at once** (START §7).

## Heads and open rulings <!-- budget 2400 -->
Open rulings: those in "Next". Housework reviews: `rulings/engine/archive/ENGINE-2026-12-27-{ba7586f,4c2cb79}-review.md`.

| Repo | Head on main | Pins and numbers |
|---|---|---|
| Engine | `e62c7b7` (PR 77) | 0.3.96, DSL v0.51 (two or three effects in one ability, Snow; open until the compiler pins it; 0.50 frozen), PlayerApi 1.44.0 (`PreviewStack`, for "Resolve all"); since 1.39.0 a new request, `LoopAnswerRequest` (bots accept). Review: `ENGINE-2027-01-01-0797751-review.md` |
| Compiler | `1a6a057` (PR 44) | engine 0.3.94, DSL 0.50. Review: `COMPILER-2027-01-01-004890f-review.md` |
| Play | `825fcad` (PR 40, card art, head `88c0632`; review: `PLAY-2027-01-01-63bbbc2-review.md`) | 0.19.0, engine 0.3.89, decks `af253b9` (303/305); bot 961/1000 (seeds 16000-16999, bot before 1.10.0; next run 18000); O-33 |

Engine carried: O-40, O-21, L2 (only Crucible's stored mana left), O-53 (D84), O-56, O-81 to O-86, **O-88** (lifelink's life isn't seen by effects that replace life gain: support no such card, like Boon Reflection, before it is fixed), O-89 (loops: D126), O-90 (described targets: D127), O-91 (play-ahead: D128 to D130), O-92 (stack preview: D131), O-93 (effect lists: D132). Asks: where a look's other cards go (PR 38); whether a stack item resolved, fizzled or was countered (PR 39); a search event; ordering cards that reach a graveyard at once (404.3); `notes/engine-asks-batch5.md`, `notes/engine-asks-batch7.md` (28 cards). Play work to do before certain cards: `notes/play-goad.md` (Glóin), `play-hidden-cards.md` (the Bridge), `play-planeswalkers.md`, `play-classes.md`, `play-ordering-names.md`, `play-sneak.md`.

## Open reviewer items <!-- budget 800 -->
- R-5: engine checks compiler verdicts: four decks done, the rest (precons, corpus) later.
- R-6, R-7, R-8 (parked): `notes/parked-r6-r7-r8.md`. R-7 is mana abilities during casting.
- R-9: prompts say what the choice does in plain words.
- R-11 (parked): no upper limit on card-file numbers; reopen before loading files not from the compiler.
- CR readings: engine `docs/cr/INTERPRETATIONS.md`.

## Coverage <!-- budget 300 -->
Compiler `1a6a057`: **Dain 77/79, Frodo 76/76, Slow Samurai 73/73, Vrondiss 77/77** (303/305). Corpus 6400/32502, precon 206/652, own 278/280. The two not supported (Mountain Stronghold, Cathedral of Serra) play as basic lands.

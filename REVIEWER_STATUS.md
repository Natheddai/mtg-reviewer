# Reviewer status (State; replaced, not appended) <!-- budget total=6000 preamble=900 -->

Budgets: START §10.3. Older text: `notes/status-archive.md`.

**For (user, 2026-11-28):** play Commander against AI bots, and have a bot play the user's decks against bots to build data for deck changes.
**Goal (user, 2026-11-27): one Commander rules engine that plays any card, nothing hard-coded.** Decks only order the work. Work order: `notes/universal-build-order.md`. Special cases to generalise when next touched: `eachCreatureOpponentsControl`, `targetArtifactOrCreatureYouControl`, `targetArtifactOrCreature`, `firstMainPhase`.
**Current milestone:** 5, ready for friends, may start while 4, housework, stays open (user, 2026-12-28; `ROADMAP.md`). **Bugs the user or friends report come before everything.**

## Next <!-- budget 1200 -->
**Duet owns `mtg-engine`** and, until 2027-01-08, `mtg-compiler` (START §7).

- **This project, now:** next is the fixes slice; screen A is merged.
- **Duet, engine:** (1) Opus, `ENGINE-2026-12-31-identical-tokens.md`; (2) `ENGINE-2026-12-31-screen-facts.md`; (3) O-87 (`…-c4d4f30-review.md`).
- **Duet, compiler** (Sonnet), `COMPILER-2026-12-31-`: (1) `combine-known-parts.md` (can start); (2) `auras-cycling-groups.md`. Why: `notes/more-cards-ranking-2026-12-31.md`.
- **This project's Play** (order: `ROADMAP.md`): `PLAY-2026-12-31-fixes-engine-and-replay.md` (can start: `relay/engine-player-0.3.87/`). Friends get one version, at the end; the user gets a build per slice (user, 2026-12-31).

Milestone 4's cost goal stays open until three slices per builder (engine, compiler, play) have merged after the housework (engine 3, compiler 1, play 0); then compare with `notes/slice-costs.md`.
**Never touch git history** until the user has made a fresh zip backup and said go. It is the last cleanup step; goal and conditions: `ROADMAP.md`, milestone 4.
**Never run both systems on one repo at once** (START §7).

## Heads and open rulings <!-- budget 2400 -->
Open rulings: those in "Next" and screen B (`ROADMAP.md`). Housework reviews: `rulings/engine/archive/ENGINE-2026-12-27-{ba7586f,4c2cb79}-review.md`.

| Repo | Head on main | Pins and numbers |
|---|---|---|
| Engine | `6c84afd` (PR 68) | 0.3.87, DSL v0.49 (v0.48 frozen; v0.46 frozen as `0.3.76/` ships it), PlayerApi 1.37.0. Review: `ENGINE-2026-12-31-7a3d5bd-review.md` |
| Compiler | `646e25b` (PR 39) | engine 0.3.86, DSL 0.49. Review: `COMPILER-2026-12-31-b9ca35a-review.md` |
| Play | `79803da` (PR 33, screen A, head `187f944`; review: `PLAY-2026-12-31-187f944-review.md`, 4 notes for the next slice) | 0.12.0, engine 0.3.85, decks `af253b9` (303/305); bot 945/1000 (seeds 15000-15999); O-33 |

Engine carried: O-40, O-21, L2 (only Crucible's stored mana left), O-53 (D84), O-56, O-81 to O-87. Asks: a search event; ordering cards that reach a graveyard at once (404.3); `notes/engine-asks-batch5.md`, `notes/engine-asks-batch7.md` (28 cards). Play work to do before certain cards: `notes/play-goad.md` (Glóin), `play-hidden-cards.md` (the Bridge), `play-planeswalkers.md`, `play-classes.md`, `play-ordering-names.md`, `play-sneak.md`.

## Open reviewer items <!-- budget 800 -->
- R-5: engine checks compiler verdicts: four decks done, the rest (precons, corpus) later.
- R-6, R-7, R-8 (parked): `notes/parked-r6-r7-r8.md`. R-7 is mana abilities during casting.
- R-9: prompts say what the choice does in plain words.
- R-11 (parked): no upper limit on card-file numbers; reopen before loading files not from the compiler.
- R-13 (low; the user, 2026-12-31): with the next engine slice that touches attacking, never its own slice: a forced attacker must take a free attack left on The Eternal Wanderer (engine O-84). Rule and both tests: `rulings/engine/archive/ENGINE-2026-12-26-d9b886c-review.md`.
- CR readings: engine `docs/cr/INTERPRETATIONS.md`.

## Coverage <!-- budget 300 -->
Compiler `646e25b`: **Dain 77/79, Frodo 76/76, Slow Samurai 73/73, Vrondiss 77/77** (303/305). Corpus 4528/32502, precon 175/652, own 278/280. The two not supported (Mountain Stronghold, Cathedral of Serra) play as basic lands.

# Reviewer status (State; replaced, not appended) <!-- budget total=6000 preamble=900 -->

Budgets: START §10.3. Older text: `notes/status-archive.md`.

**For (user, 2026-11-28):** play Commander against AI bots, and have a bot play the user's decks against bots to build data for deck changes.
**Goal (user, 2026-11-27): one Commander rules engine that plays any card, nothing hard-coded.** Decks only order the work. Work order: `notes/universal-build-order.md`. Special cases to generalise when next touched: `eachCreatureOpponentsControl`, `targetArtifactOrCreatureYouControl`, `targetArtifactOrCreature`, `firstMainPhase`.
**Current milestone:** 5, ready for friends, may start while 4, housework, stays open (user, 2026-12-28; `ROADMAP.md`). **Bugs the user or friends report come before everything.**

## Next <!-- budget 1200 -->
**Duet owns `mtg-engine` and, until Jan 8, `mtg-compiler`** (user, 2026-12-31) (START §7): one slice in each at once. This project keeps Play, the screen and the roadmap.

- **This project, now:** screen A (`PLAY-2026-12-31-screen-a-table.md`), in building.
- **Duet, engine:** (1) **now:** `ENGINE-2026-12-31-player-facing-facts.md`; (2) Opus, `ENGINE-2026-12-31-identical-tokens.md`; (3) screen facts (after screen A); (4) O-87, Opus: `ENGINE-2026-12-31-c4d4f30-review.md`.
- **Duet, compiler ("More cards"):** groundwork, then mechanic buckets, most cards finished first, not precons first (user).
- **This project's Play** (order: `ROADMAP.md`): screen A, `PLAY-2026-12-31-fixes-engine-and-replay.md` (after Duet's 1). Friends get one version, at the end; the user gets a build per slice (user, 2026-12-31).

Milestone 4's cost goal stays open until three slices per builder (engine, compiler, play) have merged after the housework (engine 2, compiler 0, play 0); then compare with `notes/slice-costs.md`.
**Never touch git history** until the user has made a fresh zip backup and said go. It is the last cleanup step; goal and conditions: `ROADMAP.md`, milestone 4.
**Never run both systems on one repo at once** (START §7).

## Heads and open rulings <!-- budget 2400 -->
Open rulings: those in "Next" and screen B (`ROADMAP.md`). Housework reviews: `rulings/engine/archive/ENGINE-2026-12-27-{ba7586f,4c2cb79}-review.md`.

| Repo | Head on main | Pins and numbers |
|---|---|---|
| Engine | `cbcba44` (PR 67) | 0.3.86, DSL v0.49 (v0.48 frozen; v0.46 frozen as `0.3.76/` ships it), PlayerApi 1.36.0. Review: `ENGINE-2026-12-31-c4d4f30-review.md` |
| Compiler | `a150d6c` (PR 38, CLAUDE.md line; code `7a132b7`, PR 34) | engine 0.3.82, DSL 0.49; next re-pin takes 0.3.83 (Battle-Mad Ronin) |
| Play | `b56540e` (PR 32; code `79f3445`) | 0.11.0, engine 0.3.85, decks `af253b9` (303/305); bot 945/1000 (seeds 15000-15999); O-33 |

Engine carried: O-40, O-21, L2 (only Crucible's stored mana left), O-53 (D84), O-56, O-81 to O-87. Asks: a search event; ordering cards that reach a graveyard at once (404.3); `notes/engine-asks-batch5.md`, `notes/engine-asks-batch7.md` (28 cards). Play work to do before certain cards: `notes/play-goad.md` (Glóin), `play-hidden-cards.md` (the Bridge), `play-planeswalkers.md`, `play-classes.md`, `play-ordering-names.md`, `play-sneak.md`.

## Open reviewer items <!-- budget 800 -->
- R-5: engine checks compiler verdicts: four decks done, the rest (precons, corpus) later.
- R-6, R-7, R-8 (parked): `notes/parked-r6-r7-r8.md`. R-7 is mana abilities during casting.
- R-9: prompts say what the choice does in plain words.
- R-11 (parked): no upper limit on card-file numbers; reopen before loading files not from the compiler.
- R-13 (low; the user, 2026-12-31): with the next engine slice that touches attacking, never its own slice: a forced attacker must take a free attack left on The Eternal Wanderer (engine O-84). Rule and both tests: `rulings/engine/archive/ENGINE-2026-12-26-d9b886c-review.md`.
- CR readings: engine `docs/cr/INTERPRETATIONS.md`.

## Coverage <!-- budget 300 -->
Compiler `af253b9`: **Dain 77/79, Frodo 76/76, Slow Samurai 73/73, Vrondiss 77/77** (303/305). Corpus 4527/32502, precon 175/652, own 278/280. The two not supported (Mountain Stronghold, Cathedral of Serra) play as basic lands.

# Reviewer status (State; replaced, not appended) <!-- budget total=6000 preamble=900 -->

Budgets: START §10.3. Older text: `notes/status-archive.md`.

**For (user, 2026-11-28):** play Commander against AI bots, and have a bot play the user's decks against bots to build data for deck changes.
**Goal (user, 2026-11-27): one Commander rules engine that plays any card, nothing hard-coded.** Decks only order the work. Work order: `notes/universal-build-order.md`. Special cases to generalise when next touched: `eachCreatureOpponentsControl`, `targetArtifactOrCreatureYouControl`, `targetArtifactOrCreature`, `firstMainPhase`.
**Current milestone:** 5, ready for friends, may start while 4, housework, stays open (user, 2026-12-28; `ROADMAP.md`). **Bugs the user or friends report come before everything.**

## Next <!-- budget 1200 -->
**Engine ownership (user, 2026-12-31):** the numbers slice is this project's last engine slice, with its review and merge. From that merge **Duet owns `mtg-engine`** (builds, reviews, merges, copies each version into `relay/`). No other engine slice here.

- **This project, now:** Engine, Opus, `ENGINE-2026-12-31-numbers-never-flip.md` (taken 12-31); Play, Sonnet, `PLAY-2026-12-31-fixes-before-friends.md`.
- **Duet, after that merge, one at a time:** (1) Sonnet, `ENGINE-2026-12-31-player-facing-facts.md`; (2) Opus, `ENGINE-2026-12-31-identical-tokens.md`; (3) screen facts (after screen A).
- **This project's Play:** `PLAY-2026-12-28-friends-build.md` (after Duet's 1), then "New game screen" in `ROADMAP.md`, then the rest of "Huge numbers".

Milestone 4's cost goal stays open until three slices per builder (engine, compiler, play) have merged after the housework (engine 1, compiler 0, play 0); then compare with `notes/slice-costs.md`.
**Never touch git history** until the user has made a fresh zip backup and said go. It is the last cleanup step; goal and conditions: `ROADMAP.md`, milestone 4.
**Never run both systems on one repo at once** (START §7).

## Heads and open rulings <!-- budget 2400 -->
Open rulings: those in "Next" and the two screen rulings in `ROADMAP.md`. Housework reviews: `rulings/engine/archive/ENGINE-2026-12-27-{ba7586f,4c2cb79}-review.md`.

| Repo | Head on main | Pins and numbers |
|---|---|---|
| Engine | `4b4405e` (PR 66) | 0.3.85, DSL v0.49 (v0.48 frozen; v0.46 frozen as `0.3.76/` ships it), PlayerApi 1.36.0. Review: `ENGINE-2026-12-31-10d02c8-review.md` |
| Compiler | `a150d6c` (PR 38, CLAUDE.md line; code `7a132b7`, PR 34) | engine 0.3.82, DSL 0.49; next re-pin takes 0.3.83 (Battle-Mad Ronin) |
| Play | `bebff3e` (PR 30, CLAUDE.md line; code `9f3f5ed`, PR 26) | 0.10.0, engine 0.3.83, decks `af253b9` (303/305); bot 929/1000 (seeds 14000-14999); O-33 |

Engine carried: O-40, O-21, L2 (only Crucible's stored mana left), O-53 (D84), O-56, O-81 to O-86. Asks: a search event; ordering cards that reach a graveyard at once (404.3); `notes/engine-asks-batch5.md`, `notes/engine-asks-batch7.md` (28 cards). Play work to do before certain cards: `notes/play-goad.md` (Glóin), `play-hidden-cards.md` (the Bridge), `play-planeswalkers.md`, `play-classes.md`, `play-ordering-names.md`, `play-sneak.md`.

## Open reviewer items <!-- budget 800 -->
- R-5: engine checks compiler verdicts: four decks done, the rest (precons, corpus) later.
- R-6, R-7, R-8 (parked): `notes/parked-r6-r7-r8.md`. R-7 is mana abilities during casting.
- R-9: prompts say what the choice does in plain words.
- R-11 (parked): no upper limit on card-file numbers; reopen before loading files not from the compiler.
- R-13 (low; the user, 2026-12-31): with the next engine slice that touches attacking, never its own slice: a forced attacker must take a free attack left on The Eternal Wanderer (engine O-84). Rule and both tests: `rulings/engine/archive/ENGINE-2026-12-26-d9b886c-review.md`.
- CR readings: engine `docs/cr/INTERPRETATIONS.md`.

## Coverage <!-- budget 300 -->
Compiler `af253b9`: **Dain 77/79, Frodo 76/76, Slow Samurai 73/73, Vrondiss 77/77** (303/305). Corpus 4527/32502, precon 175/652, own 278/280. The two not supported (Mountain Stronghold, Cathedral of Serra) play as basic lands.

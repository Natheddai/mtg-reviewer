# Reviewer status (State; replaced, not appended) <!-- budget total=6000 preamble=900 -->

Budgets: START §10.3. Older text: `notes/status-archive.md`.

**For (user, 2026-11-28):** play Commander against AI bots, and have a bot play the user's decks against bots to build data for deck changes.
**Goal (user, 2026-11-27): one Commander rules engine that plays any card, nothing hard-coded.** Decks only order the work. Work order: `notes/universal-build-order.md`. Special cases to generalise when next touched: `eachCreatureOpponentsControl`, `targetArtifactOrCreatureYouControl`, `targetArtifactOrCreature`, `firstMainPhase`.
**Current milestone:** 4, housework (`ROADMAP.md`). **Bugs the user or friends report come before everything.**

## Next <!-- budget 1200 -->
**Taken 12-27:** housework slice 1 (documents, roadmap, reading size), all four repos, branches `claude/project-thread-ui4y2e`.
1. Housework slice 2: trim slow or repeated tests only where another test catches the same mistakes; show how that was checked. After slice 1 merges.
2. Git history: not to be touched yet. When the rest is merged and nothing is in progress, stop and ask the user, who makes a backup first.
**Mark an engine slice taken here before starting; never build one marked taken** (the engine is this project's while Duet is paused; START §7).

## Heads and open rulings <!-- budget 2400 -->
No ruling is open.

| Repo | Head on main | Pins and numbers |
|---|---|---|
| Engine | `2ad30d9` (PR 61; code `8702aaa`, PR 60) | 0.3.83, DSL v0.49 (v0.48 frozen; v0.46 frozen as `0.3.76/` ships it), PlayerApi 1.36.0. Review: `ENGINE-2026-12-26-8702aaa-review.md` |
| Compiler | `298f6de` (PR 35; code `7a132b7`, PR 34) | engine 0.3.82, DSL 0.49; next re-pin takes 0.3.83 (Battle-Mad Ronin) |
| Play | `32d2281` (PR 27; code `9f3f5ed`, PR 26) | 0.10.0, engine 0.3.83, decks `af253b9` (303/305); bot 929/1000 (seeds 14000-14999); O-33 |

Engine carried: O-40, O-21, L2, O-53 (D84), O-56, O-81 to O-86. Asks: a search event; ordering cards that reach a graveyard at once (404.3); `notes/engine-asks-batch5.md`, `notes/engine-asks-batch7.md` (28 cards). Play work to do before certain cards: `notes/play-goad.md` (Glóin), `play-hidden-cards.md` (the Bridge), `play-planeswalkers.md`, `play-classes.md`, `play-ordering-names.md`, `play-sneak.md`.

## Open reviewer items <!-- budget 800 -->
- R-5: engine checks compiler verdicts: four decks done, the rest (precons, corpus) later.
- R-6, R-7, R-8 (parked): `notes/parked-r6-r7-r8.md`. R-7 is mana abilities during casting.
- R-9: prompts say what the choice does in plain words.
- R-11 (parked): no upper limit on card-file numbers; reopen before loading files not from the compiler.
- CR readings: engine `docs/cr/INTERPRETATIONS.md`.

## Coverage <!-- budget 300 -->
Compiler `af253b9`: **Dain 77/79, Frodo 76/76, Slow Samurai 73/73, Vrondiss 77/77** (303/305). Corpus 4527/32502, precon 175/652, own 278/280. The two not supported (Mountain Stronghold, Cathedral of Serra) play as basic lands.

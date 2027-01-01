# Reviewer status (State; replaced, not appended) <!-- budget total=6000 preamble=900 -->

Budgets: START §10.3. Older text: `notes/status-archive.md`.

**For (user, 2026-11-28):** play Commander against AI bots, and have a bot play the user's decks against bots to build data for deck changes.
**Goal (user, 2026-11-27): one Commander rules engine that plays any card, nothing hard-coded.** Decks only order the work. Work order: `notes/universal-build-order.md`. Special cases to generalise when next touched: `eachCreatureOpponentsControl`, `targetArtifactOrCreatureYouControl`, `targetArtifactOrCreature`, `firstMainPhase`.
**Current milestone:** 5, ready for friends, may start while 4, housework, stays open (user, 2026-12-28; `ROADMAP.md`). **Bugs the user or friends report come before everything.**

## Next <!-- budget 1200 -->
**Duet owns `mtg-engine`** and, until 2027-01-08, `mtg-compiler` (START §7).

- **This project, now:** next is screen B; screen A and the fixes slice are merged.
- **Duet, engine** (Opus): (1) `ENGINE-2026-12-31-repeat-a-loop.md` (can start; frees the compiler's 21 cards); (2) group 3 of the card ranking, ruled by (1)'s review.
- **Duet, compiler** (Sonnet), `COMPILER-2026-12-31-`: (1) PR 40: fix round (`…-3a82d78-review.md`), then merge; (2) `auras-cycling-groups.md`.
- **This project's Play** (order: `ROADMAP.md`): `PLAY-2026-12-31-screen-b-crowds.md` (can start; re-pins to `relay/engine-player-0.3.88/` first). Screen C: `engine-player-0.3.89/`. Friends get one version, at the end; the user gets a build per slice (user, 2026-12-31).

Milestone 4's cost goal stays open until three slices per builder (engine, compiler, play) have merged after the housework (engine 5, compiler 1, play 0); then compare with `notes/slice-costs.md`.
**Never touch git history** until the user has made a fresh zip backup and said go. It is the last cleanup step; goal and conditions: `ROADMAP.md`, milestone 4.
**Never run both systems on one repo at once** (START §7).

## Heads and open rulings <!-- budget 2400 -->
Open rulings: those in "Next" and screen B (`ROADMAP.md`). Housework reviews: `rulings/engine/archive/ENGINE-2026-12-27-{ba7586f,4c2cb79}-review.md`.

| Repo | Head on main | Pins and numbers |
|---|---|---|
| Engine | `4de6650` (PR 70) | 0.3.89, DSL v0.49 (v0.48 frozen; v0.46 frozen as `0.3.76/` ships it), PlayerApi 1.38.0. Review: `ENGINE-2026-12-31-21f6c34-review.md` |
| Compiler | `646e25b` (PR 39) | engine 0.3.86, DSL 0.49. Review: `COMPILER-2026-12-31-b9ca35a-review.md` |
| Play | `5c3fdc8` (PR 34, fixes slice, head `4c3bd6b`; review: `PLAY-2026-12-31-4c3bd6b-review.md`) | 0.13.0, engine 0.3.87, decks `af253b9` (303/305); bot 961/1000 (seeds 16000-16999); O-33 |

Engine carried: O-40, O-21, L2 (only Crucible's stored mana left), O-53 (D84), O-56, O-81 to O-86, **O-88** (lifelink's life isn't seen by effects that replace life gain: support no such card, like Boon Reflection, before it is fixed). Asks: a search event; ordering cards that reach a graveyard at once (404.3); `notes/engine-asks-batch5.md`, `notes/engine-asks-batch7.md` (28 cards). Play work to do before certain cards: `notes/play-goad.md` (Glóin), `play-hidden-cards.md` (the Bridge), `play-planeswalkers.md`, `play-classes.md`, `play-ordering-names.md`, `play-sneak.md`.

## Open reviewer items <!-- budget 800 -->
- R-5: engine checks compiler verdicts: four decks done, the rest (precons, corpus) later.
- R-6, R-7, R-8 (parked): `notes/parked-r6-r7-r8.md`. R-7 is mana abilities during casting.
- R-9: prompts say what the choice does in plain words.
- R-11 (parked): no upper limit on card-file numbers; reopen before loading files not from the compiler.
- CR readings: engine `docs/cr/INTERPRETATIONS.md`.

## Coverage <!-- budget 300 -->
Compiler `646e25b`: **Dain 77/79, Frodo 76/76, Slow Samurai 73/73, Vrondiss 77/77** (303/305). Corpus 4528/32502, precon 175/652, own 278/280. The two not supported (Mountain Stronghold, Cathedral of Serra) play as basic lands.

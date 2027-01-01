# Reviewer status (State; replaced, not appended) <!-- budget total=6000 preamble=900 -->

Budgets: START §10.3. Older text: `notes/status-archive.md`.

**For (user, 2026-11-28):** play Commander against AI bots, and have a bot play the user's decks against bots to build data for deck changes.
**Goal (user, 2026-11-27): one Commander rules engine that plays any card, nothing hard-coded.** Decks only order the work. Work order: `notes/universal-build-order.md`. Special cases to generalise when next touched: `eachCreatureOpponentsControl`, `targetArtifactOrCreatureYouControl`, `targetArtifactOrCreature`, `firstMainPhase`.
**Current milestone:** 5, ready for friends, may start while 4, housework, stays open (user, 2026-12-28; `ROADMAP.md`). **Bugs the user or friends report come before everything.** Beside it: the Hard bot (`ROADMAP.md`).

## Next <!-- budget 1200 -->
**Duet owns `mtg-engine`** and, until 2027-01-08, `mtg-compiler` (START §7).

- **This project, now:** card art (to build; ruling ready).
- **Duet, engine** (Opus): (1) `ENGINE-2027-01-01-stack-preview.md` (for "Resolve all"; opens with the bots' speed repair); (2) the rest of group 3 (~320 cards; ruling to write); (3) `notes/engine-ask-price-facts.md`. Then group 4, two or three effects in one ability (most cards, ~390).
- **Duet, compiler** (Sonnet): PR 43 (6,211 cards) waits on a test repair (`…-07271f5-review.md`); then `…-return-exile-clue.md` (188 more); then a re-pin per engine card slice.
- **This project's Play** (order: `ROADMAP.md`): `…-card-art.md`; then `…-resolve-all.md` (needs the stack preview). A build per slice.

Milestone 4's cost goal stays open until three slices per builder (engine, compiler, play) have merged after the housework (engine 6, compiler 3, play 0); then compare with `notes/slice-costs.md`.
**Never touch git history** until the user has made a fresh zip backup and said go. It is the last cleanup step; goal and conditions: `ROADMAP.md`, milestone 4.
**Never run both systems on one repo at once** (START §7).

## Heads and open rulings <!-- budget 2400 -->
Open rulings: those in "Next". Housework reviews: `rulings/engine/archive/ENGINE-2026-12-27-{ba7586f,4c2cb79}-review.md`.

| Repo | Head on main | Pins and numbers |
|---|---|---|
| Engine | `845601d` (PR 75) | 0.3.94, DSL v0.50 (open until the compiler takes it), PlayerApi 1.43.0; since 1.39.0 a new request, `LoopAnswerRequest` (bots accept). Infernal Scarring is mended (0.3.92); three cards the compiler must mend: `ENGINE-2027-01-01-8293f6c-review.md`. Review: `ENGINE-2027-01-01-967f0ee-review.md` |
| Compiler | `c5679be` (PR 42) | engine 0.3.90, DSL 0.49. Review: `COMPILER-2027-01-01-17f1e60-review.md` |
| Play | `060a767` (PR 39, play speed, head `5d627e3`; review: `PLAY-2027-01-01-5d627e3-review.md`) | 0.18.0, engine 0.3.89, decks `af253b9` (303/305); bot 961/1000 (seeds 16000-16999, bot before 1.10.0; next run 18000); O-33 |

Engine carried: O-40, O-21, L2 (only Crucible's stored mana left), O-53 (D84), O-56, O-81 to O-86, **O-88** (lifelink's life isn't seen by effects that replace life gain: support no such card, like Boon Reflection, before it is fixed), O-89 (loops: D126), O-90 (described targets: D127), O-91 (play-ahead: D128 to D130). Asks: where a look's other cards go (PR 38); whether a stack item resolved, fizzled or was countered (PR 39); a search event; ordering cards that reach a graveyard at once (404.3); `notes/engine-asks-batch5.md`, `notes/engine-asks-batch7.md` (28 cards). Play work to do before certain cards: `notes/play-goad.md` (Glóin), `play-hidden-cards.md` (the Bridge), `play-planeswalkers.md`, `play-classes.md`, `play-ordering-names.md`, `play-sneak.md`.

## Open reviewer items <!-- budget 800 -->
- R-5: engine checks compiler verdicts: four decks done, the rest (precons, corpus) later.
- R-6, R-7, R-8 (parked): `notes/parked-r6-r7-r8.md`. R-7 is mana abilities during casting.
- R-9: prompts say what the choice does in plain words.
- R-11 (parked): no upper limit on card-file numbers; reopen before loading files not from the compiler.
- CR readings: engine `docs/cr/INTERPRETATIONS.md`.

## Coverage <!-- budget 300 -->
Compiler `c5679be`: **Dain 77/79, Frodo 76/76, Slow Samurai 73/73, Vrondiss 77/77** (303/305). Corpus 5738/32502, precon 198/652, own 278/280. The two not supported (Mountain Stronghold, Cathedral of Serra) play as basic lands.

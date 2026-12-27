# Reviewer status (State; replaced, not appended) <!-- budget total=10000 preamble=1500 -->

Layout and budgets: START §10.3; CI `state-budget` checks them. Older text: `notes/status-archive.md` (block "2026-12-17 trim" holds this file as it stood at `0fcf1ad`).

**What it's for (user, 2026-11-28):** play a game of Commander against AI bots, and have a bot play the user's decks against other bots to build a dataset that informs upgrades, downgrades and sidegrades (full quote: archive). Milestones: `ROADMAP.md`; every ruling names the item it advances. Milestone 3 plan (active since the go; estimate re-run 2026-12-19): `notes/milestone-3-plan.md`.

**Goal (user, 2026-11-27): a universal Commander rules engine that plays any card, because nothing is hard-coded.** The four decks order the work, never the scope; every mechanic is built as the general rule. Work order: `notes/universal-build-order.md`; the engine's block map is its `docs/BLOCK_MAP.md`. Special cases to generalise when next touched: `eachCreatureOpponentsControl`, `targetArtifactOrCreatureYouControl`, `targetArtifactOrCreature` (E6b), `firstMainPhase` (detail: archive).

**Engine (user, 2026-12-25 23:46 UTC; over START §7.8): while Duet is paused, this project (MtG Builder) builds and reviews it,** one slice at a time. **Mark a slice taken in "Next 3 slices" before starting; never build one marked taken.** Its review thread merges, then puts review record, `relay/` version, engine row and cost line in one PR.

## This week <!-- budget 1000 -->
**Order (user, 2026-12-25 18:48 UTC; replaces the 12-24 order and its "start nothing else" limit, now lifted):** **no usage is held back (user, 23:46 UTC: the "keep 20%" limit is lifted);** only don't start a slice a limit would cut off midway. **Bugs the user reports from the test build come before all of this.** Don't stop between steps to ask.
1. Compiler: all 16 waiting deck cards on engine 0.3.76: merged (C14a, C14b), C15 (Crown, Leonardo, Mask check) and C16 (Strionic, Wyll's). C17 (Chaos Dragon) and C18 (Yojimbo, Lorehold Archivist): merged; 303 of 305.
2. Play 0.10.0, the finished-decks build: merged (PR 26). Next: the user's test round, fix what it finds, then friends.

## Until milestone 3 is done or January 3 <!-- budget 1750 -->
User, 2026-12-23 22:06 UTC; replaces the fast run and wins over START (§7.7 cap, §7.8 paused).
- **Sessions:** cap 300k for every thread, a ceiling, not a target. One build session per slice, two at most, never one per card; it ends when the slice is pushed. One session per ruling, one per walkthrough review, a fresh thread per review. Big steps, quiet tests, no CI polling. Resume open slices unasked after a 5-hour limit.
- **Walkthrough** only for casting, replacement, layers, copy, pause/resume or a new decision type.
- **Slices:** about 10 deck cards per engine slice, by area; next ruling ready before the PR opens; pairs only in separate areas. One compiler slice and re-pin per two engine slices. No long-tail, cleanup or process slices unless something is broken.
- The 21 deck cards once in no plan (blockers: `ENGINE-2026-12-24-cast-while-resolving.md`), the "last" ones too: order in "Next 3 slices".
- **Tests:** builders run what they changed; CI runs all. Engine CI: random games in four jobs, PlayerSurfaceTests in its own, each test in exactly one job; pull requests and `main` only. Compiler and Play: same triggers with their next slice.
- **Merge:** approval and a green pull_request run at the head; a red `main` is fixed first. One review at a time does the last step; one cost line per slice, with sessions.
- Engine order: "Next 3 slices".
- At the end: finish check (only the two banding lands replaced, listed under "Known problems" in the game), then one Play slice re-pins and makes a Windows build for the user.

## Four targets <!-- budget 900 -->
- **Four targets (user, 2026-12-24 06:30 UTC):** (1) E10 speed step done near 0.66 ms per action, then engine CI under 20 min with all 1,000 games. (2) One build and one review session per slice; cost lines give sessions, deck cards, mistakes found in review or after merge; trial of three slices from C9a, no other process change meanwhile. (3) A script plays each newly supported deck card and checks its text: build into the next compiler slice. (4) Small Play slice beside card work: packaged app played on real Windows as a `verify` skill; after E10 and C9a merge, an early self-contained build with the list of unsupported deck cards and a bug report saving seed and log.
- New rulings: goal, how we know it's done, hard limits; Magic rules and shared engine/compiler points exact. Existing rulings stand until milestone 3 is done.

## Heads and open rulings <!-- budget 1850 -->
Last merges, reviewer PRs up to 64: archive. Standing process: START §2–§3.

| Repo | Head reviewed (on main) | Pins | Open ruling |
|---|---|---|---|
| Engine | PR 61 (merge `2ad30d9`, CI only); code PR 60 `8702aaa`, 0.3.83, **DSL v0.49** (v0.48 frozen), PlayerApi 1.36.0 (`ENGINE-2026-12-26-8702aaa-review.md`; for Play also `…-04f02ec-review.md`, `…-e79fe5b-review.md`). **v0.46 is frozen as `0.3.76/` ships it (C14's pin).** Play, in `notes/`: `play-goad.md` before Glóin, `play-hidden-cards.md` before the Bridge (or games end), `play-planeswalkers.md`, `play-classes.md`, `play-ordering-names.md`, `play-sneak.md` | relay `engine-contract-` and `engine-checkcard-` `0.3.52/`, `0.3.56/`, `0.3.58/`, `0.3.60/` to `0.3.67/`, `0.3.69/` to `0.3.83/`; `engine-player-` the same without `0.3.56/`, `0.3.58/` | none. Carried: O-40, O-21, L2, O-53 (D84), O-56 (named counters, "lose" keywords), O-81 to O-86; asks: a search event, and ordering cards that reach a graveyard at once (404.3) (`PLAY-2026-12-26-7dfda3b-review.md`), `notes/engine-asks-batch5.md`, `notes/engine-asks-batch7.md` (destroy/exile artifact or enchantment, 28 cards). |
| Compiler | PR 35 (merge `298f6de`, CI only); code PR 34 `7a132b7` (merge `af253b9`), C18 (`COMPILER-2026-12-26-7a132b7-review.md`) | engine 0.3.82, DSL 0.49; relay `compiler-decks-af253b9/`, `compiler-card-status-af253b9/` | none. The next slice pins 0.3.83 (Battle-Mad Ronin) |
| Play | PR 27 (merge `32d2281`, CI only); code PR 26 `9f3f5ed` (merge `ecb952a`), play 0.10.0 (`PLAY-2026-12-26-9f3f5ed-review.md`); bot-v1 finish line 929/1000 (seeds 14000-14999) | engine 0.3.83, decks `af253b9` (303/305) | none; the user's findings come first. Carried: O-33 (bot can think up to a minute on huge boards) |

## Next 3 slices <!-- budget 2050 -->
**Engine order (user, 12-25 19:04 and 23:46 UTC),** Opus/Opus; (deck lines); reasons: `notes/engine-order.md`:
8. **Crown of Gondor**, **Leonardo** (2): merged and counted (C15).
9. The slow big boards, Mask of Memory (0): merged (engine PR 55, 0.3.78).
10. Strionic Resonator, Wyll's Reversal (2): merged (engine PR 56, 0.3.79). Counted (C16).
10b. Chaos Dragon (1), the wording of 40 cards: merged (engine PR 57, 0.3.80). Counted (C17).
11. Sagas, Summon: Yojimbo (1): merged (engine PR 58, 0.3.81). Counted (C18).
12. Lorehold Archivist (1): merged (engine PR 59, 0.3.82). Counted (C18).
13. Klauth's Will froze the game on a big mana board (0): merged (engine PR 60, 0.3.83). **No engine slice is open.**
**Taken 12-27:** housework slice 1 (docs, roadmap), all four repos.
Limits (user): one engine slice at a time; no supported card lost; no slowdown; none started that a limit would cut off midway (lately $26-35 each).
**Finish line (user, 12-25):** 303 of 305 (`ROADMAP.md` 3). Mountain Stronghold and Cathedral of Serra stay basic lands; banding is long tail.
**Milestone 3 met** (play 0.10.0, 12-26): 303 of 305, 1000 games ended, both lands listed. Left: user's test, fixes, friends.

Reviewer IDs R-n; builders O-n in `HANDOFF.md`. Closed and older: archive.
- R-5: engine checks compiler verdicts: (a) done; (b) four decks done, rest at milestone 5.
- R-6, doc fixes (parked): with the next edit of each file (`notes/parked-r6-r7-r8.md`).
- R-7: mana abilities during casting, still open: other costs mid-payment, delve, "spend as though" (`notes/parked-r6-r7-r8.md`).
- R-8 (parked): scenario files in card names (`notes/parked-r6-r7-r8.md`).
- R-9: prompts say what the choice does in plain words; in `PLAY-2026-12-25-sixteen-cards.md`.
- R-11 (parked): no upper limit on card-file numbers; reopen before loading card files not from the compiler.
CR readings: engine `docs/cr/INTERPRETATIONS.md`. Tooling: `notes/reviewer-tooling.md`.

## Coverage <!-- budget 350 -->
Compiler `af253b9`, engine pin 0.3.82 (Play: 0.3.83): **Dain 77/79, Frodo 76/76, Slow Samurai 73/73, Vrondiss 77/77** (303/305, the finish line). Corpus: all Commander-legal **4527/32502**, precon 175/652, own 278/280. Detail: archive.

## Slice log <!-- budget 400 -->
From 2026-12-23: one line per slice in `notes/slice-costs.md`. Before that:
- C7 batch 7 (compiler PR 18): Sonnet/Sonnet; 1+1+0; 2 planning/status (ruling, report+HANDOFF) vs 2 code.
- E6c (engine PR 28): Sonnet/Opus; 2+1+0; 4 planning/status vs 2 code. Usage %: user adds.

# Reviewer status (State; replaced, not appended)

**What it's for (user, 2026-11-28):** "At the very least I want to be able to play a game of commander vs ai bots, as well as have a bot play my deck(s) against other ai bots in order to develop a dataset on that deck to inform upgrades, downgrades, sidegrades, and have fun of course. With potential other features being thought of along the way." Milestones: `ROADMAP.md` (approved 2026-11-29); every ruling names the item it advances.

**Goal (user, 2026-11-27): a universal Commander rules engine that can play any card, because nothing is hard-coded.** The four decks are the yardstick and the priority order, never the scope: every mechanic is built as the general rule, and the decks only decide what comes first. Deprecated mechanics (banding, phasing, morph, flip cards…) are in scope too, since Commander allows old cards; ante is banned in Commander. **Work order (2026-11-27):** `notes/universal-build-order.md`, built from the frequency of Forge's building blocks across all 32,643 Commander-legal cards (the note's own counts use 31,597, from a paper filter the compiler later found drops 1,046 legal cards): about 60 blocks cover roughly half of all cards (an upper bound). Engine slices follow it, with the decks as yardstick and tie-breaker. The engine's map of each block to its vocabulary (supported / partial / missing, from the names only) is its `docs/BLOCK_MAP.md` (J7, `ff5def8`). Forge files (GPL-3.0) never enter our repos. Each review asks: is this the general mechanic, or a special case shaped by one card? Special cases so far, to generalise when next touched: `eachCreatureOpponentsControl` (→ "each [selector]"), `targetArtifactOrCreatureYouControl` (→ a general target selector), `firstMainPhase` (→ any phase/step trigger).

Updated 2026-12-11 (card batch 2 engine half merged). Last merges: engine PR 12 `72e517c` (0.3.37, DSL v0.26, PlayerApi 1.1.1), compiler PR 9 `e676466` (re-pin 0.3.36 + batch 1 patterns), Play PR 9 `c3f5ff0` (0.1.8). Older history: rulings, reports and git log. **History rewritten 2026-12-10:** files written before then cite old commit IDs (maps in the 2026-12-10 review files).

**Standing process (user):** builders work on branches and open pull requests; `main` has a GitHub ruleset (PR required, no force-push); the review thread merges a pull request itself (merge commit) once its verdict approves and CI is green on the head, without asking the user (2026-12-05, repeated 2026-12-10). The user decides direction and Magic rules only. **One review per card batch** (user, 2026-12-11; START §3). **No builds to the user's PC** until the user asks (2026-12-10); Play deck refreshes wait with it. Engine and Play are on .NET 10 LTS; the user has it installed. Milestone 1 done; milestone 2 (bot v1, Play) runs beside milestone 3 (decks); the interface is a local browser page (`PLAY-2026-12-05-human-seat-interface.md`).

## Heads and open rulings
| Repo | Head reviewed (on main) | Pins | Open ruling | Model |
|---|---|---|---|---|
| Engine | PR 12 `72e517c`, 0.3.37, DSL v0.26, PlayerApi 1.1.1 (`ENGINE-2026-12-11-b8ce794-review.md`) | — | none; findings J1–J2 of that review go into the batch 3 ruling | Opus |
| Compiler | PR 9 `e676466` (`COMPILER-2026-12-11-f47045f-review.md`) | engine 0.3.36; decks for Play not yet relayed | `COMPILER-2026-12-11-72e517c-batch2.md`: re-pin 0.3.37 + batch 2 patterns, drop the 4 R-5 entries (same builder thread as the engine half) | Sonnet-grade |
| Play | PR 9 `c3f5ff0`, play 0.1.8 (`PLAY-2026-12-10-deck-refresh-review.md`) | engine 0.3.35, decks `2c236a8` | none; `PLAY-2026-12-05-bot-v1-step2.md` waits for the combat preview | Opus |

**Engine open items worth knowing (the full list is the engine's `HANDOFF.md`):** O-22 `PlaceOneTrigger` rechecks the intervening "if" at placement. O-23 an A2 order-gate test failed once (0.3.21; it now reports its input and seed). O-24 retire name mode. O-26 616.1f for every event. O-27 computed amounts not yet covered (X costs, "this way", "that much", `triggerObject`, "its controller"). O-28 509.3a "blocks several" unreachable. O-30 a trigger's chosen target uses a second legality path (`TriggerTargetMatches`), safe only while targets are `controller: you`; 301.5c untested because an Equipment creature can't be written yet (multi-type cards). O-31 triggers run one effect (no "if you do" in triggers). O-32 dice results tables and modifiers (706.2–706.3). O-33 the `turn` gate only on damage replacements. O-34 the deathtouch flag outlives the SBA check (704.5h). O-35 615.12 "can't be prevented". O-36 `optional`/`search` through delayed triggers. Also: `Kindred` type missing (compiler finding, milestone 3). O-38 205.1a "becomes a [type]" set form (a `setTypes` node, schema change). New from the 0.3.33 review: a gone source's deathtouch/lifelink is read only if its printed card is a creature (`DealAbilityDamage`; 702.2b, 702.15b apply to any source; no card wrong yet).
**Reviewer notes on the engine:** (a) a permanent's prevention is told apart from a spell's shield by `ControllerIndex >= 0` (an implicit marker, D63); raise a named field when the replacement path is next touched. (b) closed in 0.3.34: both `dist/` `SHA256SUMS` list `README.md`. (c) The model line in each ruling matters: 0.3.30 was built on Sonnet where Opus was ruled.
**Compiler open items:** its own `HANDOFF.md` (its numbering is separate: compiler O-15 was Force of Savagery and Kongming, closed by the 0.3.31 re-pin; compiler O-23 is the Slow Samurai triage).

## Next (the current queue only, 1..n; replaced each time, never prepended; done items live in rulings and reports)
The card push (user chose it 2026-12-10, after this efficiency pass): `notes/card-push-plan.md`, six engine batches grouped by feature and ranked by deck cards unlocked.
1. **Card batch 2, compiler half** (`COMPILER-2026-12-11-72e517c-batch2.md`): engine half merged (0.3.37, `72e517c`); `relay/engine-{contract,checkcard,player}-0.3.37` added. Target: 22 batch 2 cards + the 8 freed batch 1 cards (reviewer ran the 0.3.37 checker on all 8: pass). One compiler PR, one review. Thorin, Mountain-king waits for batch 5; Blade of Selves for its own walkthrough.
2. **Card batch 3** per `notes/card-push-plan.md` (re-run its script after the batch 2 compiler merge); its engine ruling carries J1–J2 of `ENGINE-2026-12-11-b8ce794-review.md`.
3. Batches 4–6 the same way; re-run the plan's script after each compiler merge.
4. **Engine `PlayerApi` 1.2.0, combat preview** (`ENGINE-2026-12-05-c00d5f5.md` § Next slice, D67): unblocks bot v1 step 2 and Play UI-2. Fits between card batches whenever the user wants bots or the interface moved; until then it waits.
5. **Play** (when the user asks for a new build): one re-pin to the newest engine and decks, then bot v1 step 2 (after item 4; reviewed as T1 plus ROADMAP milestone 2's finish-line numbers; step 1's per-card role table is a declared special case whose general form is engine ask 5) and UI-2 (game log, clearer combat, graveyard/exile viewers, UI-1 finding 1: reject foreign `Host`/`Origin` or non-JSON bodies).
6. **Relay housekeeping:** keep only the pinned and next `engine-*` folders and the newest `compiler-decks-*`; delete the rest in the same commit that adds a new one.

**Reviewer tooling:** `notes/reviewer-tooling.md` (.NET install, offline restore, checker spot-checks, sweeps, ablations); official card rulings offline: `tools/card_rulings.py` over `relay/rulings/`, Scryfall bulk 2026-11-13, added 2026-12-05).

**R-7 (user, 2026-11-26):** mana abilities during casting (601.2g–h). First part ({T}-only sources tapped while paying, affordable targets) built in 0.3.34 (`deb93ed`, D68); untargeted abilities while paying (F3) built in 0.3.36; still open: other mana abilities mid-payment, convoke/improvise/delve, "spend as though". Detail: `notes/parked-r6-r7-r8.md`.

**R-8 (parked, user 2026-11-27):** scenario files the user can write in card names. Detail: `notes/parked-r6-r7-r8.md`.

**R-6 and other doc fixes, parked:** folded into whichever batch next edits each file. List: `notes/parked-r6-r7-r8.md`.

## Open items (reviewer IDs R-n; builders use their own O-n)
- R-5: the machine cross-check that the compiler's "the engine supports this card" verdict agrees with the engine on the compiler's **real output**. **(a) done:** compiler CI runs the engine's own `check-card` (relayed, vendored, .NET 8 in CI) and fails on any disagreement. **(b) first piece done** (engine `f6a4b8c`): engine CI loads and runs `check-card` on every compiled card of the four published decks, so the engine breaking a deck card fails its CI. The rest (precons, corpus) waits for milestone 5.
- R-3: Auras parked (walkthrough `2026-11-20-auras-enchantment.md` reviewed and sound; milestone 3, engine O-21).
- R-4: D41 (engine O-16): token copies ignore copied "enters with" replacement abilities; CR 707.5 says they get them, so it's a known wrong result; fix when a deck card needs it. Reference: `notes/copy-clone-replacement.md`.

## Interpretations
The list is the engine's `docs/cr/INTERPRETATIONS.md`. Read it there; no copy is kept here.

## Coverage (compiler `e676466`, engine pin 0.3.36)
**Dain 20/79, Frodo 24/76, Slow Samurai 18/73, Vrondiss 20/77** (was 18, 17, 16, 19: card batch 1, 11 deck cards). Corpus: all Commander-legal **1914/32502** (was 1766), precon 68/652, own 71/280; none lost support. 58 corpus cards compile but fail the engine checker's smoke (batch 2 must-fix) and are not counted.

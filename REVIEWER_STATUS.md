# Reviewer status (State; replaced, not appended)

**What it's for (user, 2026-11-28):** "At the very least I want to be able to play a game of commander vs ai bots, as well as have a bot play my deck(s) against other ai bots in order to develop a dataset on that deck to inform upgrades, downgrades, sidegrades, and have fun of course. With potential other features being thought of along the way." Milestones: `ROADMAP.md` (approved 2026-11-29); every ruling names the item it advances.

**Goal (user, 2026-11-27): a universal Commander rules engine that can play any card, because nothing is hard-coded.** The four decks are the yardstick and the priority order, never the scope: every mechanic is built as the general rule, and the decks only decide what comes first. Deprecated mechanics (banding, phasing, morph, flip cards…) are in scope too, since Commander allows old cards; ante is banned in Commander. **Work order (2026-11-27):** `notes/universal-build-order.md`, built from the frequency of Forge's building blocks across all 32,643 Commander-legal cards (the note's own counts use 31,597, from a paper filter the compiler later found drops 1,046 legal cards): about 60 blocks cover roughly half of all cards (an upper bound). Engine slices follow it, with the decks as yardstick and tie-breaker. The engine's map of each block to its vocabulary (supported / partial / missing, from the names only) is its `docs/BLOCK_MAP.md` (J7, `ff5def8`). Forge files (GPL-3.0) never enter our repos. Each review asks: is this the general mechanic, or a special case shaped by one card? Special cases so far, to generalise when next touched: `eachCreatureOpponentsControl` (→ "each [selector]"), `targetArtifactOrCreatureYouControl` (→ a general target selector), `firstMainPhase` (→ any phase/step trigger).

Updated 2026-12-05 (Second Opinion audit fixes). Milestone 1 is done and approved by the user. Milestone 2 (bot v1 + headless runner, builder Play, repo `mtg-play`: runner, records, random-1 and random-2 done in slices 1–3) runs beside milestone 3. Builders work on branches and open pull requests; the user merges after the review verdict. Bot v1's build waits for the engine's combat preview (user, 2026-12-05), which is the next engine slice after multi-type step 2.

## Heads and open rulings
| Repo | Head reviewed | Open ruling (sent, not yet done) | Model |
|---|---|---|---|
| Engine | `5c56424` (code `22062bd`, 0.3.32, PlayerApi 1.0.0): approved; PR 1 (`5d9d7e3`, multi-type walkthrough) approved with changes | `ENGINE-2026-12-05-5d9d7e3.md`: multiple card types, step 2 build (0.3.33, no schema cut), 302.6 mana fix for any land that is a creature, engine Start doc to branch + PR; in progress (`main` `6304119` = PR 1 merged). Its "What comes next" is superseded by `ENGINE-2026-12-05-5d9d7e3-next-correction.md` (commit with the next slice) | Opus |
| Compiler | `4a7f427` (code `c967e8e`, re-pin 0.3.32, PR 1): approved (`COMPILER-2026-12-05-c967e8e-review.md`, to commit with the next slice); PR 1 merged | `COMPILER-2026-12-05-start-docs.md`: Start doc to branch + PR and the coordinator-run project; commits the PR 1 review first. Then the re-pin to 0.3.33 after engine multi-type step 2 | Sonnet |
| Play | `46fa117` (code `7231f95`, play 0.1.2): approved (user, 2026-12-05; `PLAY-2026-12-05-slice3-review.md`, to commit with the next slice) | step 1 (walkthrough, PR 1 head `623c4e4`) **approved with changes** (`PLAY-2026-12-05-bot-v1-review.md`). `PLAY-2026-12-05-bot-v1-step2.md`: the build and the finish-line run, **waits for the engine's combat preview relayed**; it re-pins engine and decks and commits the review first | Opus |

**Engine open items worth knowing (the full list is the engine's `HANDOFF.md`):** O-22 `PlaceOneTrigger` rechecks the intervening "if" at placement. O-23 an A2 order-gate test failed once (0.3.21; it now reports its input and seed). O-24 retire name mode. O-26 616.1f for every event. O-27 computed amounts not yet covered (X costs, "this way", "that much", `triggerObject`, "its controller"). O-28 509.3a "blocks several" unreachable. O-30 a trigger's chosen target uses a second legality path (`TriggerTargetMatches`), safe only while targets are `controller: you`; 301.5c untested because an Equipment creature can't be written yet (multi-type cards). O-31 triggers run one effect (no "if you do" in triggers). O-32 dice results tables and modifiers (706.2–706.3). O-33 the `turn` gate only on damage replacements. O-34 the deathtouch flag outlives the SBA check (704.5h). O-35 615.12 "can't be prevented". O-36 `optional`/`search` through delayed triggers. Also: `Kindred` type missing (compiler finding, milestone 3).
**Reviewer notes on the engine:** (a) a permanent's prevention is told apart from a spell's shield by `ControllerIndex >= 0` (an implicit marker, D63); raise a named field when the replacement path is next touched. (b) The checker's `SHA256SUMS` omits `README.md`; owed on the next cut (ruling `f6a4b8c`, Housekeeping). (c) The model line in each ruling matters: 0.3.30 was built on Sonnet where Opus was ruled.
**Compiler open items:** its own `HANDOFF.md` (its numbering is separate: compiler O-15 was Force of Savagery and Kongming, closed by the 0.3.31 re-pin; compiler O-23 is the Slow Samurai triage).

## Next (the current queue only, 1..n; replaced each time, never prepended; done items live in rulings and reports)
1. **Engine multi-type step 2** (0.3.33, in progress): review its PR as T2 (layers, land-play and mana paths). Check its Start doc moved to branch + PR (`5d9d7e3` step 3), the 302.6 tests both ways, `cardTypeSets` the only `capabilities` change. Then relay `engine-player-`, `engine-checkcard-` and `engine-contract-0.3.33`.
2. **Engine combat preview walkthrough** (milestone 2's critical path; `notes/engine-asks-player-surface-1.1.md` ask 3 with 3b from bot v1's walkthrough, asks 1–2 alongside; ask 4 small; ask 5 later): the next engine ruling after step 2 is approved, Opus, as `ENGINE-2026-12-05-5d9d7e3-next-correction.md` orders. Then its build, the relay to Play, and bot v1's build.
3. **Play bot v1 step 2** (`PLAY-2026-12-05-bot-v1-step2.md`): start it only once the combat preview is relayed (item 2); say so here when it is. Then review it as T1 plus the finish-line numbers (≥ 70% vs three random-2, slow-game line, cross-OS). After Play re-pins to the newest deck files, delete the older `relay/compiler-decks-*` folder. Step 1's role table per card is a declared special case; its general form is engine ask 5.
4. **Compiler Start docs** (`COMPILER-2026-12-05-start-docs.md`, Sonnet): review its PR as T0/T1 (docs, the removed-clauses list). Then the compiler's re-pin to 0.3.33 once the engine's is relayed: coverage delta and every card that changes status.
5. **Milestone-3 engine order** after the combat preview: R-7, protection, Auras, amounts (`ENGINE-2026-12-05-dc1d3cf.md`); Vrondiss combo pieces first among its cards. Re-set it from all four decks when the compiler's Slow Samurai triage is in.
6. Play's `CLAUDE.md` moved to branch + PR in bot v1 step 1 (byte-identical to `rulings/play/CLAUDE.start.md`, checked); on `main` once PR 1 merges.

**Reviewer tooling:** `notes/reviewer-tooling.md` (.NET install, offline restore, checker spot-checks, sweeps, ablations).

**R-7 (user, 2026-11-26):** mana abilities during casting (601.2g–h): walkthrough first; schedule when a deck card needs it. Detail: `notes/parked-r6-r7-r8.md`.

**R-8 (parked, user 2026-11-27):** scenario files the user can write in card names. Detail: `notes/parked-r6-r7-r8.md`.

**R-6 and other doc fixes, parked:** folded into whichever slice next edits each file. List: `notes/parked-r6-r7-r8.md`.

## Open items (reviewer IDs R-n; builders use their own O-n)
- R-5: the machine cross-check that the compiler's "the engine supports this card" verdict agrees with the engine on the compiler's **real output**. **(a) done:** compiler CI runs the engine's own `check-card` (relayed, vendored, .NET 8 in CI) and fails on any disagreement. **(b) first piece done** (engine `f6a4b8c`): engine CI loads and runs `check-card` on every compiled card of the four published decks, so the engine breaking a deck card fails its CI. The rest (precons, corpus) waits for milestone 5.
- R-1 closed: games/sec, Play slice 1 (`a0f7d63`): 3.12 games/s Linux, 1.46 Windows, 2-core runners; at the 60-per-player cap (slice 2) about 0.3–0.5 games/s.
- R-2 closed: `createToken` colours (the Dragon Spirit is red and green), engine 0.3.27.
- R-3: Auras parked (walkthrough `2026-11-20-auras-enchantment.md` reviewed and sound; milestone 3, engine O-21).
- R-4: D41 (engine O-16): token copies ignore copied "enters with" replacement abilities; CR 707.5 says they get them, so it's a known wrong result; fix when a deck card needs it. Reference: `notes/copy-clone-replacement.md`.

## Interpretations
The list is the engine's `docs/cr/INTERPRETATIONS.md`. Read it there; no copy is kept here.

## Coverage (compiler `c967e8e`, engine pin 0.3.32; unchanged from `b9fede7`, whose new cards were read against Oracle: Somber Hoverguard, Mnemonic Sphere, Pristine Talisman)
**Dain 15/79, Frodo 15/76, Slow Samurai 13/73, Vrondiss 17/77** (unchanged; Sky-Blessed and Sunblade Samurai wait on engine `multi-type`). Corpus: all Commander-legal **1571/32643** (unchanged by the re-pin), precon 60/652, own 54/280.

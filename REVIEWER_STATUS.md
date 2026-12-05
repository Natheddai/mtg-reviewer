# Reviewer status (State; replaced, not appended)

**What it's for (user, 2026-11-28):** "At the very least I want to be able to play a game of commander vs ai bots, as well as have a bot play my deck(s) against other ai bots in order to develop a dataset on that deck to inform upgrades, downgrades, sidegrades, and have fun of course. With potential other features being thought of along the way." Milestones: `ROADMAP.md` (approved 2026-11-29); every ruling names the item it advances.

**Goal (user, 2026-11-27): a universal Commander rules engine that can play any card, because nothing is hard-coded.** The four decks are the yardstick and the priority order, never the scope: every mechanic is built as the general rule, and the decks only decide what comes first. Deprecated mechanics (banding, phasing, morph, flip cards…) are in scope too, since Commander allows old cards; ante is banned in Commander. **Work order (2026-11-27):** `notes/universal-build-order.md`, built from the frequency of Forge's building blocks across all 32,643 Commander-legal cards (the note's own counts use 31,597, from a paper filter the compiler later found drops 1,046 legal cards): about 60 blocks cover roughly half of all cards (an upper bound). Engine slices follow it, with the decks as yardstick and tie-breaker. The engine's map of each block to its vocabulary (supported / partial / missing, from the names only) is its `docs/BLOCK_MAP.md` (J7, `ff5def8`). Forge files (GPL-3.0) never enter our repos. Each review asks: is this the general mechanic, or a special case shaped by one card? Special cases so far, to generalise when next touched: `eachCreatureOpponentsControl` (→ "each [selector]"), `targetArtifactOrCreatureYouControl` (→ a general target selector), `firstMainPhase` (→ any phase/step trigger).

Updated 2026-12-04 (audit before the Second Opinion's check). Milestone 1 is done and approved by the user; milestone 2 (bot v1 + headless runner, builder Play, repo `mtg-play`) runs beside milestone 3. Three rulings are out, none committed yet. Engine `779df1a` (code `f6a4b8c`) and compiler `6dc3e98` are as last reviewed; `mtg-play` is README only. The Second Opinion compared its milestone-2 setup proposal with the rulings (the file can't be pushed to `mtg-management`): differences adopted or placed (903.5 deck legality → milestone 5; per-card dataset counts → milestone 6; bot styles → decided by the user).

## Heads and open rulings
| Repo | Head reviewed | Open ruling (sent, not yet done) | Model |
|---|---|---|---|
| Engine | `f6653ff` (step 1 `docs/PLAYER_API.md`, approved) | `ENGINE-2026-12-04-f6653ff.md`: go for step 2 with additions, amended after the Second Opinion's check (`mtg-management` `8d72f20`, all six points verified and adopted): `PlayerSeat` handle, generic rejections for hidden ids, `Affordable` + `ManaPlan` over both mana-ability kinds ({T}-only plans) and affordable activations, `CardFacts` limited to known cards, combat on the view, face-down obligation, `LogToJson` `\n`. Ready to relay | Opus |
| Compiler | `ee29b6c` (code `03b91df`, triage of all four decks: 226 unsupported) | `COMPILER-2026-12-04-03b91df.md`: build the two free wins (Sky-Blessed, Sunblade Samurai), bring the `multi-effect`/`tap-untap` labels in line | Sonnet |
| Play | `0b0f036` (code `a0f7d63`, play 0.1.0): slice 1 approved | `PLAY-2026-12-04-slice1-review.md`: **slice 2 now** (play 0.1.1): `GrantedKeywords` fix (random-1 1.0.1), one rebuild, cap 60 turns per player (`play-record/2`), game-length summary | Sonnet |

**Engine open items worth knowing (the full list is the engine's `HANDOFF.md`):** O-22 `PlaceOneTrigger` rechecks the intervening "if" at placement. O-23 an A2 order-gate test failed once (0.3.21; it now reports its input and seed). O-24 retire name mode. O-26 616.1f for every event. O-27 computed amounts not yet covered (X costs, "this way", "that much", `triggerObject`, "its controller"). O-28 509.3a "blocks several" unreachable. O-30 a trigger's chosen target uses a second legality path (`TriggerTargetMatches`), safe only while targets are `controller: you`; 301.5c untested because an Equipment creature can't be written yet (multi-type cards). O-31 triggers run one effect (no "if you do" in triggers). O-32 dice results tables and modifiers (706.2–706.3). O-33 the `turn` gate only on damage replacements. O-34 the deathtouch flag outlives the SBA check (704.5h). O-35 615.12 "can't be prevented". O-36 `optional`/`search` through delayed triggers. Also: `Kindred` type missing (compiler finding, milestone 3).
**Reviewer notes on the engine:** (a) a permanent's prevention is told apart from a spell's shield by `ControllerIndex >= 0` (an implicit marker, D63); raise a named field when the replacement path is next touched. (b) The checker's `SHA256SUMS` omits `README.md`; owed on the next cut (ruling `f6a4b8c`, Housekeeping). (c) The model line in each ruling matters: 0.3.30 was built on Sonnet where Opus was ruled.
**Compiler open items:** its own `HANDOFF.md` (its numbering is separate: compiler O-15 was Force of Savagery and Kongming, closed by the 0.3.31 re-pin; compiler O-23 is the Slow Samurai triage).

## Next
0. Engine step 1 reviewed 2026-12-04 (ruling `f6653ff`, carries Play's `LogToJson` finding). **Still to do: re-set the milestone-3 engine order from the four-deck triage** (compiler `03b91df` report §2: by cards unblocked, `keywords-new` 6, `entry-other` 6, `static-conditional` 5) before the engine's next slice after 0.3.32. **Decided by the user (2026-12-04):** random-1 frozen, and **random-2** (taps sources for a cast) is bot v1's yardstick; the turn cap is **60 turns per player** (240 engine turns for four), with step and log caps scaled, and a **slow-game line of 25 turns per player** (bot v1 is wrong if more than 5% of its games pass it). Both go in Play's next ruling (re-pin + bot v1 groundwork); see `notes/bot-v1-decisions.md` §2, §6.
1. Reviews as each builder pushes: engine step 1 (`PLAYER_API.md`, read as a design; the Second Opinion checks it, as a hard-to-undo surface); the compiler's triage, then **re-set the milestone-3 engine order from all four decks** (the user asked for it); Play slice 1 (Windows/Linux byte-identical records, the 1,000-game run, games/sec).
2. **Bot v1** is decided by the user (`notes/bot-v1-decisions.md`): write its ruling after Play slice 1 and engine 0.3.32 are approved. If judging combat honestly needs it, ask the engine for a combat dry run rather than have the bot copy combat rules.
3. When engine 0.3.32 lands: relay `engine-player-0.3.32/` to Play (its re-pin ruling) and `engine-contract-0.3.32/` + `engine-checkcard-0.3.32/` to the compiler.

**Reviewer tooling:** `notes/reviewer-tooling.md` (.NET install, offline restore, checker spot-checks, sweeps, ablations).

**R-7 (user, 2026-11-26):** mana abilities during casting (601.2g–h): walkthrough first; schedule when a deck card needs it. Detail: `notes/parked-r6-r7-r8.md`.

**R-8 (parked, user 2026-11-27):** scenario files the user can write in card names. Detail: `notes/parked-r6-r7-r8.md`.

**R-6 and other doc fixes, parked:** folded into whichever slice next edits each file. List: `notes/parked-r6-r7-r8.md`.

## Open items (reviewer IDs R-n; builders use their own O-n)
- R-5: the machine cross-check that the compiler's "the engine supports this card" verdict agrees with the engine on the compiler's **real output**. **(a) done:** compiler CI runs the engine's own `check-card` (relayed, vendored, .NET 8 in CI) and fails on any disagreement. **(b) first piece done** (engine `f6a4b8c`): engine CI loads and runs `check-card` on every compiled card of the four published decks, so the engine breaking a deck card fails its CI. The rest (precons, corpus) waits for milestone 5.
- R-1 closed: games/sec, Play slice 1 (`a0f7d63`): 3.12 games/s Linux, 1.46 Windows, 2-core runners.
- R-2 closed: `createToken` colours (the Dragon Spirit is red and green), engine 0.3.27.
- R-3: Auras parked (walkthrough `2026-11-20-auras-enchantment.md` reviewed and sound; milestone 3, engine O-21).
- R-4: D41 (engine O-16): token copies ignore copied "enters with" replacement abilities; CR 707.5 says they get them, so it's a known wrong result; fix when a deck card needs it. Reference: `notes/copy-clone-replacement.md`.

## Interpretations
The list is the engine's `docs/cr/INTERPRETATIONS.md`. Read it there; no copy is kept here.

## Coverage (compiler `cb453d1`; reviewer check: Frodo, Determined Hero read against Oracle; the two other gained cards are checker-only changes)
**Dain 15/79, Frodo 15/76, Slow Samurai 13/73, Vrondiss 17/77** (was 15, 14, 13, 17; all four commanders supported). Corpus: all Commander-legal **1561/32643** (was 1558), precon 59/652, own 54/280 (four decks, basics included).

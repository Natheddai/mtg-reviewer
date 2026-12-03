# Reviewer status (State; replaced, not appended)

**What it's for (user, 2026-11-28):** "At the very least I want to be able to play a game of commander vs ai bots, as well as have a bot play my deck(s) against other ai bots in order to develop a dataset on that deck to inform upgrades, downgrades, sidegrades, and have fun of course. With potential other features being thought of along the way." Milestones: `ROADMAP.md` (approved 2026-11-29); every ruling names the item it advances.

**Goal (user, 2026-11-27): a universal Commander rules engine that can play any card, because nothing is hard-coded.** The four decks are the yardstick and the priority order, never the scope: every mechanic is built as the general rule, and the decks only decide what comes first. Deprecated mechanics (banding, phasing, morph, flip cards…) are in scope too, since Commander allows old cards; ante is banned in Commander. **Work order (2026-11-27):** `notes/universal-build-order.md`, built from the frequency of Forge's building blocks across all 32,643 Commander-legal cards (the note's own counts use 31,597, from a paper filter the compiler later found drops 1,046 legal cards): about 60 blocks cover roughly half of all cards (an upper bound). Engine slices follow it, with the decks as yardstick and tie-breaker. The engine's map of each block to its vocabulary (supported / partial / missing, from the names only) is its `docs/BLOCK_MAP.md` (J7, `ff5def8`). Forge files (GPL-3.0) never enter our repos. Each review asks: is this the general mechanic, or a special case shaped by one card? Special cases so far, to generalise when next touched: `eachCreatureOpponentsControl` (→ "each [selector]"), `targetArtifactOrCreatureYouControl` (→ a general target selector), `firstMainPhase` (→ any phase/step trigger).

Updated 2026-12-03 (second review: engine 0.3.26 approved; Second Opinion audit of `e740177` adopted, three fixes verified and applied). Describes engine `71029c5` (code `be8fbc9`, 0.3.26, DSL v0.19) and compiler `095205a` (0.3.25, approved). Relayed: contract + checker 0.3.26 (0.3.24 removed; 0.3.25 kept until the compiler re-pins). Rulings out: `ENGINE-2026-12-03-708cf4d.md`, `COMPILER-2026-12-03-095205a.md`.

## Heads and open rulings
| Repo | Head reviewed | Open ruling (sent, not yet done) | Model |
|---|---|---|---|
| Engine | `71029c5` | `ENGINE-2026-12-03-708cf4d.md`: checker computed-amount fix; `createToken` and `attach` in triggers (R-2 colours), token abilities, `sacrifice` self; then the "you may" walkthrough and stop; 0.3.27 | **Opus** (fresh chat) |
| Compiler | `095205a` | `COMPILER-2026-12-03-095205a.md`: re-pin 0.3.26, bushido, block / dealt-damage / "enters or attacks" triggers, triggered self pump; Konda; fourth deck if the export arrives | **Sonnet** (fresh chat) |

**Open bugs (engine):** O-22: `PlaceOneTrigger` rechecks the intervening "if" at placement. O-23: the A2 gate now reports its input and seed (0.3.26); likely cause stale version pins in the reflected tests (builder's finding). O-28: 509.3a "blocks several" unreachable (one blocker, one assignment). Gaps: O-24 retire name mode; O-26 616.1f for every event; O-27 what computed amounts don't cover (X costs, dice, "this way", "that much", `triggerObject`, "its controller"). Milestone 1's remaining work, in order: `ROADMAP.md` "What's left of milestone 1" (the only list).

## Next
1. Engine push (0.3.27 + the "you may" walkthrough): T2 read of triggered `createToken`/`attach`, token abilities, `sacrifice`; confirm the checker now passes Dogpile/Spitting Earth/Torrent of Fire (`scratch/c_*.json`); T2 read of the walkthrough (one general yes/no decision, I8 logging, replay, bots, 903.9b's relation); relay 0.3.27. Compiler push (0.3.26): sweep, gained cards against Oracle, Konda supported. Then rule: engine "you may" code (after the walkthrough), the compiler's v0.20 follow-up, then Frodo's turn-conditioned prevention (slice 4).
2. **Milestone 1, re-decided by the user (2026-11-29, relayed with the Second Opinion audit), replacing the R-9 reading of the same day:** four unique decks, the fourth being *Slow Samurai* (Konda, Lord of Eiganjo, mono-white, archidekt.com/decks/27382495; the user supplies the export for the compiler's `data/decks/`). Done when the four commanders are fully supported, a 4-player game runs from the four decklists with each still-unsupported card a basic land of its commander's colours, and the 903 tests pass in CI. Full deck lines stay milestone 3. The scope list is in `ROADMAP.md`.
3. **The bot, runner and interface builder** is a separate chat and repo (working name `mtg-play`), started later **when the user chooses**, not gated on milestone 1. Its app must run on Windows (milestone 4's interface requirement). When it starts: the user creates the repo; the engine documents and versions the player-program surface (the DLL already ships in the checker relay); the reviewer writes the new builder's Start doc and first ruling.

**Reviewer tooling:** `notes/reviewer-tooling.md` (.NET install, offline restore, checker spot-checks, sweeps, ablations).

**R-7 (user, 2026-11-26):** mana abilities during casting (601.2g–h): walkthrough first; schedule when a deck card needs it. Detail: `notes/parked-r6-r7-r8.md`.

**R-8 (parked, user 2026-11-27):** scenario files the user can write in card names. Detail: `notes/parked-r6-r7-r8.md`.

**R-6 and other doc fixes, parked:** folded into whichever slice next edits each file. List: `notes/parked-r6-r7-r8.md`.

## Open items (reviewer IDs R-n; builders use their own O-n)
- R-5: the machine cross-check that the compiler's "the engine supports this card" verdict agrees with the engine on the compiler's **real output**. **(a) done:** compiler CI runs the engine's own `check-card` (published in the engine's `dist/`, relayed to `relay/engine-checkcard-<version>/`, vendored by the compiler, .NET 8 in CI) and fails on any disagreement (ruled `574f06c`, approved `4f99abb`, zero disagreements). **(b) open, not yet ruled:** engine CI runs `check-card` on the compiler's published output (via `relay/`), which catches the engine breaking cards that used to work. Today the engine's CI still checks only its random corpus (2000 generated files) and the 30 `examples-v06`.
- R-1: engine games/sec benchmark in CI (not ruled).
- R-2: `createToken` colors slot: folded into engine slice 3 (`createToken` in triggers; Vrondiss's red and green Dragon Spirit).
- R-3: Auras parked (walkthrough `2026-11-20-auras-enchantment.md` reviewed and sound; resume after the Commander basics).
- R-4: D41 (engine O-16), shipped in C1: token copies ignore copied "enters with" replacement abilities. CR 707.5 makes the right answer level-1 clear (the token gets them), so it's a known wrong result; fix when a deck card needs it. Reference: `notes/copy-clone-replacement.md` (copy/clone/counters/replacement distinctions, CR 2026-11-06, with engine status).

## Interpretations
The list is the engine's `docs/cr/INTERPRETATIONS.md`. Read it there; no copy is kept here.

## Coverage (compiler `095205a`; reviewer sweep: +35 compiler-stage, 0 lost)
**Dain 15/79 (Dáin himself now supported), Frodo 14/76, Vrondiss 16/77, Slow Samurai: not yet in the compiler (export not given; 4/70 non-basic at `4e19593`, Second Opinion's count).** Corpus: all Commander-legal **1464/32643** (another 27 correct spells held back by the engine checker bug above), precon 56/652, own 44/220.

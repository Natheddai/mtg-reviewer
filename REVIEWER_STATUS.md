# Reviewer status (State; replaced, not appended)

**What it's for (user, 2026-11-28):** "At the very least I want to be able to play a game of commander vs ai bots, as well as have a bot play my deck(s) against other ai bots in order to develop a dataset on that deck to inform upgrades, downgrades, sidegrades, and have fun of course. With potential other features being thought of along the way." Milestones: `ROADMAP.md` (approved 2026-11-29); every ruling names the item it advances.

**Goal (user, 2026-11-27): a universal Commander rules engine that can play any card, because nothing is hard-coded.** The four decks are the yardstick and the priority order, never the scope: every mechanic is built as the general rule, and the decks only decide what comes first. Deprecated mechanics (banding, phasing, morph, flip cards…) are in scope too, since Commander allows old cards; ante is banned in Commander. **Work order (2026-11-27):** `notes/universal-build-order.md`, built from the frequency of Forge's building blocks across all 32,643 Commander-legal cards (the note's own counts use 31,597, from a paper filter the compiler later found drops 1,046 legal cards): about 60 blocks cover roughly half of all cards (an upper bound). Engine slices follow it, with the decks as yardstick and tie-breaker. The engine's map of each block to its vocabulary (supported / partial / missing, from the names only) is its `docs/BLOCK_MAP.md` (J7, `ff5def8`). Forge files (GPL-3.0) never enter our repos. Each review asks: is this the general mechanic, or a special case shaped by one card? Special cases so far, to generalise when next touched: `eachCreatureOpponentsControl` (→ "each [selector]"), `targetArtifactOrCreatureYouControl` (→ a general target selector), `firstMainPhase` (→ any phase/step trigger).

Updated 2026-12-03 (third review). Describes engine `0dd2077` (code `03ec5f9`, 0.3.27, DSL v0.20; "you may" walkthrough `55a36c4` approved with changes) and compiler `28d0a7a` (0.3.26, approved: **Konda supported**). Relayed: contract + checker 0.3.27 (0.3.25 removed; 0.3.26 kept until the compiler re-pins). Rulings out: `ENGINE-2026-12-03-55a36c4.md` (slice 4a triggered targets + attach + flying smoke fix, 0.3.28; then 4b "you may", 0.3.29), `COMPILER-2026-12-03-28d0a7a.md` (re-pin 0.3.27, triggered tokens, token abilities, sacrifice).

## Heads and open rulings
| Repo | Head reviewed | Open ruling (sent, not yet done) | Model |
|---|---|---|---|
| Engine | `0dd2077` | `ENGINE-2026-12-03-55a36c4.md`: 4a triggered targets (603.3d) + `attach` in triggers + checker flying-smoke fix (0.3.28, v0.21); then 4b "you may" (0.3.29, v0.22), no further walkthrough | **Opus** (fresh chat each) |
| Compiler | `28d0a7a` | `COMPILER-2026-12-03-28d0a7a.md`: re-pin 0.3.27 (27 spells should flip), triggered `createToken` + token abilities + `sacrifice` | **Sonnet** (fresh chat) |

**Open bugs (engine):** O-22: `PlaceOneTrigger` rechecks the intervening "if" at placement. O-23: the A2 gate now reports its input and seed (0.3.26); likely cause stale version pins in the reflected tests (builder's finding). O-28: 509.3a "blocks several" unreachable (one blocker, one assignment). Gaps: O-24 retire name mode; O-26 616.1f for every event; O-27 what computed amounts don't cover (X costs, dice, "this way", "that much", `triggerObject`, "its controller"). Milestone 1's remaining work, in order: `ROADMAP.md` "What's left of milestone 1" (the only list).

## Next
1. Engine push 4a (0.3.28): T2 read of trigger-target placement (603.3b/d, 608.2b), `AbilityTargetsRequest` + trigger id, triggered `attach` (701.3a–c, 301.5c); Araba Mothrider passes the new checker (`scratch/d_Araba_Mothrider.json`); relay 0.3.28. Then 4b (0.3.29): T2 read of `OptionalEffectRequest`, the trigger effect-list runner (digest), changes 1–3 of the ruling. Compiler push (0.3.27, pushed: head `1b350c1`, includes Slow Samurai 11/73; Second Opinion audited it: CI green, regenerations byte-identical, 44 cards right): sweep, gained cards against Oracle, the 27 spells flipped. Then rule the compiler's v0.21/v0.22 follow-ups ("you may", targets, attach: Vrondiss and Frodo) and engine slice 5 (Frodo's turn-conditioned prevention) and 6 (dice).
   - **Put in the next compiler ruling** (Second Opinion compiler audit at `1b350c1`, 2026-12-03, `mtg-management` `reports/2026-12-03-compiler-audit.md`; all four verified by the reviewer):
     1. `docs/INVARIANTS.md` cites `tests/test_unlock_ranking.py` (deleted in `75ed7b9`; the test is now `tests/test_ranking_blockers.py::test_the_sacrifice_cost_follows_the_manifest`) and `test_every_pattern_has_a_negative_case_or_is_allowlisted` (now `tests/test_pattern_audit.py::test_every_pattern_has_a_negative_case`). Fix both, and add a `docs-lint` check that every `tests/<file>.py::<name>` in INVARIANTS exists.
     2. `HANDOFF.md`: name the report file, not "newest file" (same-day names sort by hash).
     3. `HANDOFF.md` "Version and head" (463 words): keep only the current pin, checker and stamp; the history is in `reports/`.
     4. `docs/PERCHANCE_JOB.md` title "stamped 0.8" (the intake stamps the manifest's `dsl`, now 0.20). O-3: close it, or say what it adds now that R-5(a) runs the checker on every compiled card.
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

## Coverage (compiler `28d0a7a`; reviewer sweep: +14 compiler-stage, 0 lost)
**Dain 15/79 (Dáin supported), Frodo 14/76, Vrondiss 16/77, Slow Samurai: no deck file yet (export not given). Konda supported.** Corpus: all Commander-legal **1476/32643** (27 correct spells held back by the 0.3.26 checker; fixed in 0.3.27, they flip at the re-pin), precon 56/652, own 44/220.

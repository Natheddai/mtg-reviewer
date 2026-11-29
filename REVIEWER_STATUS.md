# Reviewer status (State; replaced, not appended)

**What it's for (user, 2026-11-28):** "At the very least I want to be able to play a game of commander vs ai bots, as well as have a bot play my deck(s) against other ai bots in order to develop a dataset on that deck to inform upgrades, downgrades, sidegrades, and have fun of course. With potential other features being thought of along the way." Milestones: `ROADMAP.md` (approved 2026-11-29); every ruling names the item it advances.

**Goal (user, 2026-11-27): a universal Commander rules engine that can play any card, because nothing is hard-coded.** The three decks are the yardstick and the priority order, never the scope: every mechanic is built as the general rule, and the decks only decide what comes first. Deprecated mechanics (banding, phasing, morph, flip cards…) are in scope too, since Commander allows old cards; ante is banned in Commander. **Work order (2026-11-27):** `notes/universal-build-order.md`, built from the frequency of Forge's building blocks across all 32,643 Commander-legal cards (the note's own counts use 31,597, from a paper filter the compiler later found drops 1,046 legal cards): about 60 blocks cover roughly half of all cards (an upper bound). Engine slices follow it, with the decks as yardstick and tie-breaker. The engine's map of each block to its vocabulary (supported / partial / missing, from the names only) is its `docs/BLOCK_MAP.md` (J7, `ff5def8`). Forge files (GPL-3.0) never enter our repos. Each review asks: is this the general mechanic, or a special case shaped by one card? Special cases so far, to generalise when next touched: `eachCreatureOpponentsControl` (→ "each [selector]"), `targetArtifactOrCreatureYouControl` (→ a general target selector), `firstMainPhase` (→ any phase/step trigger).

Updated 2026-11-29. Describes engine `b6a7358` (code `9919ea8`, 0.3.22, DSL v0.17: cost modifiers part 2 + printed colours approved; relay 0.3.22 contract (complete pack) + checker staged) and compiler `f2076dc` (0.3.21: cost-modifier sentences approved). Rulings out: `ENGINE-2026-11-29-9919ea8.md` (command zone walkthrough; user chose this 2026-11-29), `COMPILER-2026-11-29-f2076dc.md` (re-pin 0.3.22, colour indicator, counted and activated cost modifiers).

## Heads and open rulings
| Repo | Head reviewed | Open ruling (sent, not yet done) | Model |
|---|---|---|---|
| Engine | `b6a7358` | `ENGINE-2026-11-29-9919ea8.md`: command zone walkthrough (docs only, stop) | **Opus** (fresh chat) |
| Compiler | `f2076dc` | `COMPILER-2026-11-29-f2076dc.md`: re-pin 0.3.22, `colors`, counted + activated cost modifiers | **Sonnet** (fresh chat) |

**Open bugs (engine):** A–F fixed (F = printed colours, 0.3.22). O-22: `PlaceOneTrigger` rechecks the intervening "if" at placement. O-23: one unexplained `A2OrderGateTests` failure (not reproduced in 5 reviewer runs). Gaps: no command zone (now in design), no protection keyword (702.16, queued).

## Next
1. Compiler push (re-pin 0.3.22 + cost modifiers part 2): T1; check every newly supported card against Oracle text; play compiled Dwarven Mauler in engine 0.3.22 (equip discount on itself only); confirm Embercleave, The Lonely Mountain and Earthquake Dragon stay unsupported for their other parts.
2. Engine push (command zone walkthrough, roadmap milestone 1): T2 read; check every 903/704.6c-d rule quoted from the file; next ruling also asks the builder to update `docs/BLOCK_MAP.md` (it still marks `static:ReduceCost` missing after the 0.3.21–0.3.22 cost modifiers; Second Opinion); consider a Second Opinion (replacement + SBA choice + new decisions, hard to undo).
3. When milestone 1 lands: set up the bot builder (`ROADMAP.md`, user chose a new builder + repo). The user creates the repo (working name `mtg-play`); the engine's next ruling after milestone 1 adds publishing the game API with each release; the reviewer writes the new builder's Start doc and first ruling.

**Reviewer tooling:** `apt-get update && apt-get install -y dotnet-sdk-8.0` works in this sandbox (Ubuntu 24.04). To build engine tests, copy the repo to a scratch folder and run `dotnet restore --source <empty dir>` first (nuget.org is blocked; no packages are needed); then `dotnet relay/engine-checkcard-<ver>/MtgEngine.Tests.dll check-card <file.json>` spot-checks any card JSON (exit 0 pass / 2 unsupported / 1 fail).

**R-7 (user, 2026-11-26): mana abilities during casting (601.2g–h).** The engine is pool-first (D29): mana floats within a step and empties on each step change (checked `ApplyStep`), but no mana ability can be activated between announcing a spell and paying. Real order (CR 601.2a, f, g, h; user confirmed): the card goes to the stack, modes and targets are chosen, the total cost is determined, then mana abilities, then payment. Same result for ordinary mana. Differs for X/target-dependent costs, convoke/improvise/delve, and mana-ability triggers mid-cast. A decision-type change, so walkthrough first; schedule when a deck card needs it. Natural to pair with the Adventure slice, which touches casting. **Design idea for whoever plans it:** model "spend mana as though it were…" effects (Mycosynth Lattice, Celestial Dawn, Sunglasses of Urza; CR 609.4b–c) as a pool-to-cost payment table: allowing effects add entries, restricting effects remove them (an idea from Forge's design notes, not their code).

**R-8 (parked, user 2026-11-27): scenario files.** A plain-text setup format (life totals, cards by name in each zone, active player and step) that the engine loads and plays, so the user can write a Magic scenario in card names and see the engine's result directly, instead of only reading a builder's description. Schedule when enough cards are playable to make it worthwhile.

**Parked, folded into whichever slice next edits each file (none is read at session start):** R-6 engine CONTRIBUTING: cut to steps 2, 6, 8 and point the rest to Start (steps 3, 4, 7 duplicate it); add the schema-conformance CI step to lines 16–18; the step-7 ruling-filename pattern isn't followed (2 of the last 6). Engine `src/README.md` ("schema current v0.5", points to `src/DESIGN.md` as the DSL contract): point to ARCHITECTURE + COMPILER_README, mark DESIGN.md historical. Compiler `README.md`: drop version facts ("v0.1–v0.6, v0.8", "live pin: 0.3.3"), "Invariants: CLAUDE.md", `pytest -q`; point to HANDOFF. Compiler `docs/PERCHANCE_JOB.md` title "stamped 0.8". Second Opinion, 2026-11-26.

## Open items (reviewer IDs R-n; builders use their own O-n)
- R-5: the machine cross-check that the compiler's "the engine supports this card" verdict agrees with the engine on the compiler's **real output**. **(a) done:** compiler CI runs the engine's own `check-card` (published in the engine's `dist/`, relayed to `relay/engine-checkcard-<version>/`, vendored by the compiler, .NET 8 in CI) and fails on any disagreement (ruled `574f06c`, approved `4f99abb`, zero disagreements). **(b) open, not yet ruled:** engine CI runs `check-card` on the compiler's published output (via `relay/`), which catches the engine breaking cards that used to work. Today the engine's CI still checks only its random corpus (2000 generated files) and the 30 `examples-v06`.
- R-1: engine games/sec benchmark in CI (not ruled).
- R-2: `createToken` colors slot (with the Treasure/tokens slice).
- R-3: Auras parked (walkthrough `2026-11-20-auras-enchantment.md` reviewed and sound; resume after the Commander basics).
- R-4: D41 (engine O-16), shipped in C1: token copies ignore copied "enters with" replacement abilities. CR 707.5 makes the right answer level-1 clear (the token gets them), so it's a known wrong result; fix when a deck card needs it. Reference: `notes/copy-clone-replacement.md` (copy/clone/counters/replacement distinctions, CR 2026-11-06, with engine status).

## Interpretations
The list is the engine's `docs/cr/INTERPRETATIONS.md` (INT-1 to INT-15 at `b6a7358`). Read it there; no copy is kept here.

## Coverage (compiler `d958460`; the 40 gained cards pass checkers 0.3.21 and 0.3.22)
**Dain 13/79, Frodo 14/76, Vrondiss 16/77.** Corpus: all Commander-legal **1444/32643**, precon 56/652, own 42/220.

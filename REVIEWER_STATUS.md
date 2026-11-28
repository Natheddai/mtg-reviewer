# Reviewer status (State; replaced, not appended)

**Goal (user, 2026-11-27): a universal Commander rules engine that can play any card, because nothing is hard-coded.** The three decks are the yardstick and the priority order, never the scope: every mechanic is built as the general rule, and the decks only decide what comes first. Deprecated mechanics (banding, phasing, morph, flip cards…) are in scope too, since Commander allows old cards; ante is banned in Commander. **Work order (2026-11-27):** `notes/universal-build-order.md`, built from the frequency of Forge's building blocks across all 31,597 Commander-legal cards: about 60 blocks cover roughly half of all cards (an upper bound). Engine slices follow it, with the decks as yardstick and tie-breaker. In slice J (item 7): map each block name in that note to the engine's vocabulary (supported / partial / missing), from the names only, never from Forge's files. Forge files (GPL-3.0) never enter our repos. Each review asks: is this the general mechanic, or a special case shaped by one card? Special cases so far, to generalise when next touched: `eachCreatureOpponentsControl` (→ "each [selector]"), `targetArtifactOrCreatureYouControl` (→ a general target selector), `firstMainPhase` (→ any phase/step trigger).

Updated 2026-11-27. Describes engine `43bd30f` (slice I approved, 0.3.16; report `d311b70`; relay 0.3.16 incremental contract + checker staged) and compiler `69f2bcf` (corpus line + v0.5 retirement approved, pinned 0.3.15; report `b0e43da`). Rulings out: engine `ENGINE-2026-11-27-d311b70.md`, compiler `COMPILER-2026-11-27-b0e43da.md`.

## Heads and open rulings
| Repo | Head reviewed | Open ruling (sent, not yet done) | Model |
|---|---|---|---|
| Engine | `d311b70` | `ENGINE-2026-11-27-d311b70.md`: slice J, walkthroughs for Bug A (simultaneous entrants count each other) and Bug B (a leaving player discards others' staged resolution), loader guard, checker smoke mana, I22 test, seed 288, block map | **Opus** |
| Compiler | `b0e43da` | `COMPILER-2026-11-27-b0e43da.md`: re-pin 0.3.16 + search recognisers (no 2+ cards to battlefield) + universe 32,643 + O-14 + id check | Sonnet (fresh chat) |

**Session-start overhaul:** done and approved on both sides (2026-11-26). The evidence-line format works.

**Open bugs (engine, both reproduced 2026-11-27 in a scratch copy):** A: a multi-card search to the battlefield lets the later card's `unless` count the earlier one (INT-6); no deck card has the shape. B: `LeavePlayer` clears staged resolution whoever leaves, so a search restarts after its reveal (104.3a, 800.4a).

## Next
1. Engine J0 walkthroughs: full read before any commit-path code (walkthroughs always stop).
2. Compiler push: rerun the corpus line; sample ~25 newly supported cards against Oracle text (the checker doesn't test meaning).
**Engine queue after J's fixes (from the compiler's triage `9665132`, by cards whose only engine gap it is):** 1 search library (done in I); 2 cost modifiers (6); 3 other entry effects, incl. other-scope "enter tapped" = O-15 (6); 4 new keywords: shroud, can't be blocked, protection, landwalk… (4); 5 conditional statics (4); 6 multi-face, in progress (4); 7 new trigger events (3, blocks 26); 8 createToken in triggers (3, blocks 16: Gold Pan, Goldvein Pick, Thorin); 9 rules changes (3); 10 mass spell pumps and grants (3).

**Reviewer tooling:** `apt-get update && apt-get install -y dotnet-sdk-8.0` works in this sandbox (Ubuntu 24.04). To build engine tests, copy the repo to a scratch folder and run `dotnet restore --source <empty dir>` first (nuget.org is blocked; no packages are needed); then `dotnet relay/engine-checkcard-<ver>/MtgEngine.Tests.dll check-card <file.json>` spot-checks any card JSON (exit 0 pass / 2 unsupported / 1 fail).

**R-7 (user, 2026-11-26): mana abilities during casting (601.2g–h).** The engine is pool-first (D29): mana floats within a step and empties on each step change (checked `ApplyStep`), but no mana ability can be activated between announcing a spell and paying. Real order (CR 601.2a, f, g, h; user confirmed): the card goes to the stack, modes and targets are chosen, the total cost is determined, then mana abilities, then payment. Natural to pair with the Adventure slice, which touches casting. **Design idea for whoever plans it:** model "spend mana as though it were…" effects (Mycosynth Lattice, Celestial Dawn, Sunglasses of Urza; CR 609.4b–c) as a pool-to-cost payment table: allowing effects add entries, restricting effects remove them (an idea from Forge's design notes, not their code).

**R-8 (parked, user 2026-11-27): scenario files.** A plain-text setup format (life totals, cards by name in each zone, active player and step) that the engine loads and plays, so the user can write a Magic scenario in card names and see the engine's result directly, instead of only reading a builder's description. Schedule when enough cards are playable to make it worthwhile. Same result for ordinary mana. Differs for X/target-dependent costs, convoke/improvise/delve, and mana-ability triggers mid-cast. A decision-type change, so walkthrough first; schedule when a deck card needs it.

**Parked, folded into whichever slice next edits each file (none is read at session start):** R-6 engine CONTRIBUTING: cut to steps 2, 6, 8 and point the rest to Start (steps 3, 4, 7 duplicate it); add the schema-conformance CI step to lines 16–18; the step-7 ruling-filename pattern isn't followed (2 of the last 6). Engine `src/README.md` ("schema current v0.5", points to `src/DESIGN.md` as the DSL contract): point to ARCHITECTURE + COMPILER_README, mark DESIGN.md historical. Compiler `README.md`: drop version facts ("v0.1–v0.6, v0.8", "live pin: 0.3.3"), "Invariants: CLAUDE.md", `pytest -q`; point to HANDOFF. Compiler `docs/PERCHANCE_JOB.md` title "stamped 0.8". Second Opinion, 2026-11-26.

**Process freeze: lifted 2026-11-27** (its condition, C1 landed + compiler re-pinned, was met). Keep process work to fixes of things actually broken.

## Open items (reviewer IDs R-n; builders use their own O-n)
- R-5 (**top priority after the overhaul**): the machine cross-check that the compiler's "the engine supports this card" verdict agrees with the engine on the compiler's **real output**. Today the engine checks a random corpus (2000 generated files) and the 30 `examples-v06`, not the compiler's compiled cards or accepted translations. Plan, both sides (compiler side first if only one fits): **(a) compiler CI** runs the engine's own `check-card` (a framework-dependent build the engine publishes in its own repo and names in its report; the reviewer copies it to `relay/engine-checkcard-<version>/` with SHA256SUMS; compiler CI installs .NET 8) on every output card and translation, against the pinned release, and fails on any disagreement. A bad compiler change then fails at the compiler's push. **(b) engine CI** runs `check-card` on the compiler's published output (via `relay/`), which catches the engine breaking cards that used to work.
- R-1: engine games/sec benchmark in CI (not ruled).
- R-2: `createToken` colors slot (with the Treasure/tokens slice).
- R-3: Auras parked (walkthrough `2026-11-20-auras-enchantment.md` reviewed and sound; resume after the Commander basics).
- R-4: D41 (engine O-16), shipped in C1: token copies ignore copied "enters with" replacement abilities. CR 707.5 makes the right answer level-1 clear (the token gets them), so it's a known wrong result; fix when a deck card needs it. Reference: `notes/copy-clone-replacement.md` (copy/clone/counters/replacement distinctions, CR 2026-11-06, with engine status).

## Interpretations issued (index; full text in the engine's `docs/cr/INTERPRETATIONS.md`)
INT-1 replaced SBA still performed → loop → draw · INT-2 a static's "you" = the running controller (layers 2/4) · INT-3 a replacement existing before an event applies even if its source leaves in it · INT-4 one event = an SBA batch / destroyAll / CreateTokens / combat damage step / declare attackers · INT-5 an unqualified deals-damage trigger fires once per event; a recipient-qualified one once per recipient · INT-6 `unless` is read before the move; simultaneous entrants don't count; "basic" = supertype · INT-10 Cultivate's lone card enters the battlefield tapped.

## Coverage (compiler `69f2bcf` + engine checker 0.3.15; reviewer reran the corpus line)
**Dain 11/79, Frodo 10/76, Vrondiss 10/77.** Corpus: all Commander-legal 934/31597, precon 39/652, own 30/220 (universe becomes 32,643 with the next compiler slice).

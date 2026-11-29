# Reviewer status (State; replaced, not appended)

**Goal (user, 2026-11-27): a universal Commander rules engine that can play any card, because nothing is hard-coded.** The three decks are the yardstick and the priority order, never the scope: every mechanic is built as the general rule, and the decks only decide what comes first. Deprecated mechanics (banding, phasing, morph, flip cards…) are in scope too, since Commander allows old cards; ante is banned in Commander. **Work order (2026-11-27):** `notes/universal-build-order.md`, built from the frequency of Forge's building blocks across all 31,597 Commander-legal cards: about 60 blocks cover roughly half of all cards (an upper bound). Engine slices follow it, with the decks as yardstick and tie-breaker. In slice J (item 7): map each block name in that note to the engine's vocabulary (supported / partial / missing), from the names only, never from Forge's files. Forge files (GPL-3.0) never enter our repos. Each review asks: is this the general mechanic, or a special case shaped by one card? Special cases so far, to generalise when next touched: `eachCreatureOpponentsControl` (→ "each [selector]"), `targetArtifactOrCreatureYouControl` (→ a general target selector), `firstMainPhase` (→ any phase/step trigger).

Updated 2026-11-29. Describes engine `db10bd7` (code `11dcff7`, 0.3.21, DSL v0.16: cost modifiers part 1 approved; relay 0.3.21 contract + checker staged) and compiler `fb9e670` (approved). Rulings out: `ENGINE-2026-11-29-11dcff7.md`, `COMPILER-2026-11-29-fb9e670.md`.

## Heads and open rulings
| Repo | Head reviewed | Open ruling (sent, not yet done) | Model |
|---|---|---|---|
| Engine | `db10bd7` | `ENGINE-2026-11-29-11dcff7.md`: P1 printed colours from mana cost (not identity), P2 static ablation check, cost modifiers part 2 (counted, activated) | **Opus** (fresh chat) |
| Compiler | `fb9e670` | `COMPILER-2026-11-29-fb9e670.md`: re-pin 0.3.21 (v0.16), cost-modifier sentences | **Sonnet** (fresh chat) |

**Session-start overhaul:** done and approved on both sides (2026-11-26). The evidence-line format works.

**Open bugs (engine):** A–E fixed. F (P1, pre-existing): printed colours come from colour identity, so a Forest is green. O-22 (engine's item): `PlaceOneTrigger` rechecks the intervening "if" at placement. Gap to raise with user: **no command zone** (no casting commanders, no tax 903.8, no commander damage) — proposed as the next walkthrough after part 2.

**.NET setup note (user, 2026-11-27):** done in both builders' `CLAUDE.md`.

## Next
1. Engine push (part 2 + P1): T2 read of the `Costs.cs` changes and the colour function; probes: Forest not green; Dryad Arbor shape (`colors`) green; protection both ways; Equip {1} on Mauler = {0}; equip offered only-with-discount; Embercleave with 0/2/7 attackers; count changes after lock-in; Mauler's discount on another creature's equip. Copy the checker to `relay/`.
2. At the compiler's re-pin to 0.3.22: it must emit `colors` from Scryfall's colour indicator (364 cards; Crimson/Crookshank Kobolds and Kobolds of Kher Keep are supported now and would go colourless otherwise).
3. Compiler push: rerun the corpus line (expect 1404 at the re-pin, then gains); meaning-check every modifier shape; play Pearl Medallion and Defense Grid compiled in engine 0.3.21 (merge compiled cards first: the engine's test deck has same-id cards).
4. Command zone: if the user agrees, the next engine slice after part 2 is its walkthrough.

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
INT-1 replaced SBA still performed → loop → draw · INT-2 a static's "you" = the running controller (layers 2/4) · INT-3 a replacement existing before an event applies even if its source leaves in it · INT-4 one event = an SBA batch / destroyAll / CreateTokens / combat damage step / declare attackers · INT-5 an unqualified deals-damage trigger fires once per event; a recipient-qualified one once per recipient · INT-6 `unless` is read before the move; simultaneous entrants don't count; "basic" = supertype · INT-10 Cultivate's lone card enters the battlefield tapped · INT-11 (608.2m) a resolving instant, sorcery or ability whose controller leaves finishes; parts touching the leaver do nothing; the departed controller's later choices are unsettled (engine to declare an approximation). In the engine's file since `a3d2e85`. · INT-12 (608.2f, 614.4; a reading, not settled) Cultivate's two moves are one event. In the engine's file since `6e448f0`.

## Coverage (compiler `fb9e670`; checker 0.3.19 and 0.3.21 agree)
**Dain 13/79, Frodo 12/76, Vrondiss 13/77.** Corpus: all Commander-legal **1404/32643**, precon 50/652, own 37/220.

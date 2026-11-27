# Reviewer status (State; replaced, not appended)

Updated 2026-11-26 (handover to a fresh reviewer chat). Describes engine `eb03fc5` (slice F approved 2026-11-27 after T2 read, release `8f8bd59` = 0.3.13, DSL v0.13), release `d81d54b` = 0.3.12; Adventure walkthrough approved), release `fa224d1` = 0.3.11, DSL v0.12), release `89afa3e` = 0.3.10, DSL v0.11), compiler `ed6c0e2`, mtg-reviewer as pushed with this file.

## Heads and open rulings
| Repo | Head reviewed | Open ruling (sent, not yet done) | Model |
|---|---|---|---|
| Engine | `8f8bd59` (0.3.13, DSL v0.13; Adventure approved, one bug found) | `ENGINE-2026-11-27-eb03fc5.md`: G0 counterspell-remainder Adventure fix, G1 Bofur/Glóin effects, G2 checker harness (compiler O-9), republish checker | **Opus** |
| Compiler | `a81c4fc` (pinned 0.3.11; Equipment + Sol Ring approved: **Dain 7/79, Frodo 7/76, Vrondiss 5/77**) | `COMPILER-2026-11-27-a81c4fc.md`: blocker triage (compiler-only vs engine gap) + ≥5 cards of compiler-only recognisers | Sonnet |

**Access test done 2026-11-26:** fresh builder chats test-pushed their rulings (engine `473846d`, compiler `4812e24`) with plain git, no plugin. The user then sent both "go"; the next pushes are the docs-overhaul slices.

**This slice touches:** session-start overhaul v2.3 (`proposals/2026-11-26-session-start-overhaul-v2.md`).

## Next
1. Both overhauls approved 2026-11-26; engine Start fixes `8dc9690` approved (CI green, ruling verbatim, reverse lint ablated). Engine C0+C1 push (go message carries the CONTRIBUTING step-7 one-liner): T2 full read (walkthrough approved in 4c2faf9), INT-6 tests, v0.11 has no `affected`, ablations shown.
2. Fresh-chat acceptance test ×3, **after** each builder's Start fixes land (before them, step 2 reports a false "stale"), using the builder instructions amended 2026-11-26 (text in the proposal's "Start messages" section). The real test needs the overhaul push (before it, the fallback path runs). Pass = the first reply's first line is the step-6 evidence line, and the builder reads only what Start points to. Run it again after the first real slice.
3. Engine: slice G (ruled): G0 fix +  spell `grantKeyword` (two keywords), spell damage to each creature your opponents control, a "first main phase" step trigger with a triggered `addMana`; Bofur and Glóin load after G. Multi-face split by layout: Adventure (CR 716; Bofur, Glóin) walkthrough in E; then preparation (CR 723, Lorehold Archivist), transform (CR 712, Path of Mettle); Auras (R-3).
4. Compiler: blocker triage + compiler-only recognisers (ruled); re-pin to the engine release after G (Adventure, Bofur, Glóin, fixed checker; delete the Kor Halberd allowlist entry). R-5 (a) done 2026-11-27: `output/v06/deck-report.md` is the deck metric; reports must copy oracle text from data. **The old deck line (4/79, 7/76, 3/77) came from `unlock_ranking.py`, a wording heuristic that never runs the compiler; it's retired as the metric.**

**R-7 (user, 2026-11-26): mana abilities during casting (601.2g–h).** The engine is pool-first (D29): mana floats within a step and empties on each step change (checked `ApplyStep`), but no mana ability can be activated between announcing a spell and paying. Real order (CR 601.2a, f, g, h; user confirmed): the card goes to the stack, modes and targets are chosen, the total cost is determined, then mana abilities, then payment. Natural to pair with the Adventure slice, which touches casting. Same result for ordinary mana. Differs for X/target-dependent costs, convoke/improvise/delve, and mana-ability triggers mid-cast. A decision-type change, so walkthrough first; schedule when a deck card needs it.

**Parked until after the re-pin:** R-6 engine CONTRIBUTING: cut to steps 2, 6, 8 and point the rest to Start (steps 3, 4, 7 duplicate it); add the schema-conformance CI step to lines 16–18; the step-7 ruling-filename pattern isn't followed (2 of the last 6). Engine `src/README.md` ("schema current v0.5", points to `src/DESIGN.md` as the DSL contract): point to ARCHITECTURE + COMPILER_README, mark DESIGN.md historical. Compiler `README.md`: drop version facts ("v0.1–v0.6, v0.8", "live pin: 0.3.3"), "Invariants: CLAUDE.md", `pytest -q`; point to HANDOFF. Compiler `docs/PERCHANCE_JOB.md` title "stamped 0.8". Second Opinion, 2026-11-26.

**Process freeze (Second Opinion, 2026-11-26):** since 11-21 almost every commit has been process. No new process items until C1 lands and the compiler re-pins; only fixes to what's broken.

## Open items (reviewer IDs R-n; builders use their own O-n)
- R-5 (**top priority after the overhaul**): the machine cross-check that the compiler's "the engine supports this card" verdict agrees with the engine on the compiler's **real output**. Today the engine checks a random corpus (2000 generated files) and the 30 `examples-v06`, not the compiler's compiled cards or accepted translations. Plan, both sides (compiler side first if only one fits): **(a) compiler CI** runs the engine's own `check-card` (a framework-dependent build the engine publishes in its own repo and names in its report; the reviewer copies it to `relay/engine-checkcard-<version>/` with SHA256SUMS; compiler CI installs .NET 8) on every output card and translation, against the pinned release, and fails on any disagreement. A bad compiler change then fails at the compiler's push. **(b) engine CI** runs `check-card` on the compiler's published output (via `relay/`), which catches the engine breaking cards that used to work.
- R-1: engine games/sec benchmark in CI (not ruled).
- R-2: `createToken` colors slot (with the Treasure/tokens slice).
- R-3: Auras parked (walkthrough `2026-11-20-auras-enchantment.md` reviewed and sound; resume after the Commander basics).
- R-4: D41 (engine O-16), shipped in C1: token copies ignore copied "enters with" replacement abilities. CR 707.5 makes the right answer level-1 clear (the token gets them), so it's a known wrong result; fix when a deck card needs it. Reference: `notes/copy-clone-replacement.md` (copy/clone/counters/replacement distinctions, CR 2026-11-06, with engine status).

## Interpretations issued (index; full text in the engine's `docs/cr/INTERPRETATIONS.md`)
INT-1 replaced SBA still performed → loop → draw · INT-2 a static's "you" = the running controller (layers 2/4) · INT-3 a replacement existing before an event applies even if its source leaves in it · INT-4 one event = an SBA batch / destroyAll / CreateTokens / combat damage step / declare attackers · INT-5 an unqualified deals-damage trigger fires once per event; a recipient-qualified one once per recipient · INT-6 (to record in C1; source in ruling 5a5c02b) `unless` is read before the move; simultaneous entrants don't count; "basic" = supertype.

## Deck coverage (compiler + engine checker, engine 0.3.11)
**Real (2026-11-27, compiler `a81c4fc` + engine checker 0.3.11): Dain 7/79, Frodo 7/76, Vrondiss 5/77** (was 5/0/3 at `4f99abb`). Dain: Aerial Responder, Basilisk Collar, Command Tower, Plateau, Radiant Summit, Sword of Vengeance, Twinscroll Shaman. Frodo: Basilisk Collar, Darksteel Plate, Fireshrieker, Loxodon Warhammer, Swiftfoot Boots, Sword of Vengeance, Vulshok Morningstar. Vrondiss: Arcane Signet, Cinder Glade, Command Tower, Sol Ring, Swiftfoot Boots. Top blockers: "equip {M}" (88), "equipped creature gets +N/+N" (10), "as an additional cost… discard a card" (8), "storied" (6), "equip legendary creature {M}" (6). (The older 4/79, 7/76, 3/77 came from the `unlock_ranking.py` wording heuristic and were wrong in both directions.)

# Reviewer status (State; replaced, not appended)

Updated 2026-11-27. Describes engine `2b38e8b` (slice G approved after T2 read; release `0ec3d66` = 0.3.14, DSL v0.14; relay 0.3.14 contract + checker staged) and compiler `a81c4fc` (pinned 0.3.11). Rulings out: engine `ENGINE-2026-11-27-2b38e8b.md`, compiler `COMPILER-2026-11-27-9665132.md`.

## Heads and open rulings
| Repo | Head reviewed | Open ruling (sent, not yet done) | Model |
|---|---|---|---|
| Engine | `0ec3d66` (0.3.14, DSL v0.14; slice G approved: Bofur, Glóin, Kor Halberd fix) | `ENGINE-2026-11-27-2b38e8b.md`: H1 intrinsic land mana code (G3 Q1 two abilities, Q2 fold on load, Q3 gate, Q4 no schema version), H2 library-search walkthrough | **Opus** |
| Compiler | `9665132` (pinned 0.3.11; triage + 9 cards approved: **Dain 7/79, Frodo 9/76, Vrondiss 9/77**) | `COMPILER-2026-11-27-9665132.md`: O-11 (`ManifestOracle` checks replacement bodies), O-12 (activated-ability sentence guard); then wait for the re-pin | Sonnet |

**Session-start overhaul:** done and approved on both sides (2026-11-26). The evidence-line format works: fresh builder chats open with `access: anchor …, N docs-only commits since, head …, push dry-run ok, CI success …`.

**This slice touches:** engine G (Adventure fix, Bofur/Glóin, checker, intrinsic-mana walkthrough); compiler triage.

## Next
1. Engine H push: H1 intrinsic mana (T2 read: characteristics view, both orders), H2 search walkthrough for approval.
2. Compiler O-11/O-12 push (short). The compiler-only pile has run out for whole cards (2026-11-27).
**Engine queue after G + H (from the compiler's triage `9665132`, by cards whose only engine gap it is):** 1 search library (7: Arid Mesa, Cultivate, Dwarven Recruiter, Open the Armory, Rampant Growth, Steelshaper's Gift, Sylvan Tutor); 2 cost modifiers (6); 3 other entry effects, incl. other-scope "enter tapped" = O-15 (6); 4 new keywords: shroud, can't be blocked, protection, landwalk… (4); 5 conditional statics (4); 6 multi-face, in progress (4); 7 new trigger events (3, blocks 26); 8 createToken in triggers (3, blocks 16: Gold Pan, Goldvein Pick, Thorin); 9 rules changes (3); 10 mass spell pumps and grants (3).
3. Compiler re-pin: after O-11/O-12, to the latest relay release (0.3.14 is staged now: Bofur, Glóin, Kor Halberd fix; or H's release if it has landed, which also brings back Plateau, Radiant Summit and Cinder Glade) (Adventure, Bofur, Glóin, fixed checker; delete the Kor Halberd allowlist entry; basic-typed lands back once the manifest declares intrinsic mana).

**Reviewer tooling:** `apt-get update && apt-get install -y dotnet-runtime-8.0` works in this sandbox (Ubuntu 24.04); then `dotnet relay/engine-checkcard-<ver>/MtgEngine.Tests.dll check-card <file.json>` spot-checks any card JSON (exit 0 pass / 2 unsupported / 1 fail).

**R-7 (user, 2026-11-26): mana abilities during casting (601.2g–h).** The engine is pool-first (D29): mana floats within a step and empties on each step change (checked `ApplyStep`), but no mana ability can be activated between announcing a spell and paying. Real order (CR 601.2a, f, g, h; user confirmed): the card goes to the stack, modes and targets are chosen, the total cost is determined, then mana abilities, then payment. Natural to pair with the Adventure slice, which touches casting. Same result for ordinary mana. Differs for X/target-dependent costs, convoke/improvise/delve, and mana-ability triggers mid-cast. A decision-type change, so walkthrough first; schedule when a deck card needs it.

**Parked, folded into whichever slice next edits each file (none is read at session start):** R-6 engine CONTRIBUTING: cut to steps 2, 6, 8 and point the rest to Start (steps 3, 4, 7 duplicate it); add the schema-conformance CI step to lines 16–18; the step-7 ruling-filename pattern isn't followed (2 of the last 6). Engine `src/README.md` ("schema current v0.5", points to `src/DESIGN.md` as the DSL contract): point to ARCHITECTURE + COMPILER_README, mark DESIGN.md historical. Compiler `README.md`: drop version facts ("v0.1–v0.6, v0.8", "live pin: 0.3.3"), "Invariants: CLAUDE.md", `pytest -q`; point to HANDOFF. Compiler `docs/PERCHANCE_JOB.md` title "stamped 0.8". Second Opinion, 2026-11-26.

**Process freeze: lifted 2026-11-27** (its condition, C1 landed + compiler re-pinned, was met). Keep process work to fixes of things actually broken.

## Open items (reviewer IDs R-n; builders use their own O-n)
- R-5 (**top priority after the overhaul**): the machine cross-check that the compiler's "the engine supports this card" verdict agrees with the engine on the compiler's **real output**. Today the engine checks a random corpus (2000 generated files) and the 30 `examples-v06`, not the compiler's compiled cards or accepted translations. Plan, both sides (compiler side first if only one fits): **(a) compiler CI** runs the engine's own `check-card` (a framework-dependent build the engine publishes in its own repo and names in its report; the reviewer copies it to `relay/engine-checkcard-<version>/` with SHA256SUMS; compiler CI installs .NET 8) on every output card and translation, against the pinned release, and fails on any disagreement. A bad compiler change then fails at the compiler's push. **(b) engine CI** runs `check-card` on the compiler's published output (via `relay/`), which catches the engine breaking cards that used to work.
- R-1: engine games/sec benchmark in CI (not ruled).
- R-2: `createToken` colors slot (with the Treasure/tokens slice).
- R-3: Auras parked (walkthrough `2026-11-20-auras-enchantment.md` reviewed and sound; resume after the Commander basics).
- R-4: D41 (engine O-16), shipped in C1: token copies ignore copied "enters with" replacement abilities. CR 707.5 makes the right answer level-1 clear (the token gets them), so it's a known wrong result; fix when a deck card needs it. Reference: `notes/copy-clone-replacement.md` (copy/clone/counters/replacement distinctions, CR 2026-11-06, with engine status).

## Interpretations issued (index; full text in the engine's `docs/cr/INTERPRETATIONS.md`)
INT-1 replaced SBA still performed → loop → draw · INT-2 a static's "you" = the running controller (layers 2/4) · INT-3 a replacement existing before an event applies even if its source leaves in it · INT-4 one event = an SBA batch / destroyAll / CreateTokens / combat damage step / declare attackers · INT-5 an unqualified deals-damage trigger fires once per event; a recipient-qualified one once per recipient · INT-6 (to record in C1; source in ruling 5a5c02b) `unless` is read before the move; simultaneous entrants don't count; "basic" = supertype.

## Deck coverage (compiler + engine checker, engine 0.3.11)
**Real (2026-11-27, compiler `9665132` + engine checker 0.3.11, checker run locally): Dain 7/79, Frodo 9/76, Vrondiss 9/77.** Plateau, Radiant Summit, Cinder Glade are out until intrinsic land mana (engine G3/H). New this slice: Dwarven Provisioner, Clifftop Retreat (Dain); Arcane Encyclopedia, Hedron Archive (Frodo); Commander's Sphere, The Autonomous Furnace, The Hunter Maze, Skyship Stalker, Mossfire Valley (Vrondiss).

# Reviewer status (State; replaced, not appended)

Updated 2026-11-26 (handover to a fresh reviewer chat). Describes engine `067d585` (+ ruling commit `473846d`), compiler `bf9b05e` (+ ruling commit `4812e24`), mtg-reviewer as pushed with this file.

## Heads and open rulings
| Repo | Head reviewed | Open ruling (sent, not yet done) | Model |
|---|---|---|---|
| Engine | `067d585` (0.3.9, schema v0.10) | `ENGINE-2026-11-26-4c2faf9.md`: session-start overhaul (docs). C0+C1 approved, coded in the next ruling | Sonnet now; Opus for C |
| Compiler | `a4af883` (pinned 0.3.8; overhaul approved) | `COMPILER-2026-11-26-a4af883.md`: owed C2/C8 tests, recogniser rules to DESIGN_NOTE, step-4 lint line | Sonnet |

**Access test done 2026-11-26:** fresh builder chats test-pushed their rulings (engine `473846d`, compiler `4812e24`) with plain git, no plugin. The user then sent both "go"; the next pushes are the docs-overhaul slices.

**This slice touches:** session-start overhaul v2.3 (`proposals/2026-11-26-session-start-overhaul-v2.md`).

## Next
1. Review the engine overhaul push (removed-lines check, open-item IDs, docs lint green and ablated). Compiler overhaul done 2026-11-26.
2. Fresh-chat acceptance test ×3, using the builder instructions amended 2026-11-26 (text in the proposal's "Start messages" section). The real test needs the overhaul push (before it, the fallback path runs). Pass = the first reply's first line is the step-6 evidence line, and the builder reads only what Start points to. Run it again after the first real slice.
3. Engine: C0 (counters across zone change, F3 step-trigger scope) + C1 (self enter-tapped/untapped/with-counters, `unless`, INT-6), Opus. Then Commander basics (color identity mana), Treasure, multi-face.
4. Compiler: the owed-tests slice now; then idle until C ships, then re-pin and the enters-tapped recognisers.

## Open items (reviewer IDs R-n; builders use their own O-n)
- R-5 (**top priority after the overhaul**): the machine cross-check that the compiler's "the engine supports this card" verdict agrees with the engine on the compiler's **real output**. Today the engine checks a random corpus (2000 generated files) and the 30 `examples-v06`, not the compiler's compiled cards or accepted translations. Plan, both sides (compiler side first if only one fits): **(a) compiler CI** runs the engine's own `check-card` (a framework-dependent build the engine publishes in its own repo and names in its report; the reviewer copies it to `relay/engine-checkcard-<version>/` with SHA256SUMS; compiler CI installs .NET 8) on every output card and translation, against the pinned release, and fails on any disagreement. A bad compiler change then fails at the compiler's push. **(b) engine CI** runs `check-card` on the compiler's published output (via `relay/`), which catches the engine breaking cards that used to work.
- R-1: engine games/sec benchmark in CI (not ruled).
- R-2: `createToken` colors slot (with the Treasure/tokens slice).
- R-3: Auras parked (walkthrough `2026-11-20-auras-enchantment.md` reviewed and sound; resume after the Commander basics).
- R-4: declared approximation to come with C1: token copies ignore self enter-modifications.

## Interpretations issued (index; full text in the engine's `docs/cr/INTERPRETATIONS.md`)
INT-1 replaced SBA still performed → loop → draw · INT-2 a static's "you" = the running controller (layers 2/4) · INT-3 a replacement existing before an event applies even if its source leaves in it · INT-4 one event = an SBA batch / destroyAll / CreateTokens / combat damage step / declare attackers · INT-5 an unqualified deals-damage trigger fires once per event; a recipient-qualified one once per recipient · INT-6 (to record in C1) `unless` is read before the move; simultaneous entrants don't count.

## Deck coverage (compiler ranking, manifest 0.3.8)
12/217 distinct cards fully covered (dain 4/79, frodo 7/76, vrondiss 3/77). 89 cards are one blocker away; the biggest groups are the enters-tapped family 6, multi-face 4, color-identity mana 3, Treasure 2.

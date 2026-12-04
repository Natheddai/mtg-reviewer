# Milestone 1 review: Commander basics and the four commanders

2026-12-04 · **approved by the user 2026-12-04**; milestone 2 started beside milestone 3 the same day. Replaced by milestone 2's review when that closes; not a running log.

**In plain terms:** the first finish line has passed on machine numbers. Your four commanders (Dáin, Frodo, Konda, Vrondiss) each play as written in the engine and in the compiler, and a four-player Commander game from your four decklists runs in CI. What the game does not yet show is *good play*: with random players the commanders are almost never cast. That is what milestone 2 (the bot) is for. What I need from you: approve this review, and choose what starts next (last section).

## Did the finish line pass? Yes, on these numbers
| Finish line item | Evidence |
|---|---|
| Dáin, Frodo, Vrondiss and Konda each fully supported | Each deck file's commander line has status `supported` (compiler `cb453d1`, engine pin 0.3.31, DSL v0.24); the engine's checker passes every compiled card in `cards`, 66 cards over the four decks, none failing (engine `f6a4b8c`). |
| A 4-player game runs from the four decklists, each unsupported card a basic land of its commander's colours | Engine `f6a4b8c`: seeds 0–9, seat order Dáin, Frodo, Konda, Vrondiss, 40 life, command zone; no error, no illegal state, replay equals the log, each seed twice with the same digest; CI `test` success. I re-ran the seven deck-game tests myself (7 passed). |
| The 903 (Commander) tests pass in CI | The command-zone tests run inside the same CI `test` job (success on `f6a4b8c`; gate 1 reported 829 passed, fuzz 1000 PASS). The 1000 earlier seeded games kept the same log digest through the last two engine slices. |

The three commanders' own abilities also have end-to-end scenario tests built from the compiler's cards: Frodo (prevention on his controller's turn but not an opponent's, the attach trigger), Dáin (damage equal to the Dwarves you control, to each opponent), Vrondiss (enrage → Dragon Spirit → it sacrifices itself on damage). Konda's keywords (vigilance, indestructible, bushido 5) were pinned in earlier slices.

## What took longer than expected
- **The replacement path.** Frodo's one sentence ("during your turn, prevent all damage that would be dealt to Frodo") turned out to sit on a rules mistake that was already there: a permanent's "prevent 1 of that damage" wore out like a one-time shield (CR 615.7 vs 615.10). Fixing it needed a written walkthrough, a ruling and an Opus slice, and it changed the outcome (not the verdict) of already-pinned tests. Replacement code is where the cost is; budget for it again when auras, copy effects or "can't be prevented" (615.12) come up.
- **Hand-offs between three builders.** A feature needs an engine slice, then a relay, then a compiler re-pin, then a republish. Frodo's prevention line needed all four steps in turn. This is the price of the engine/compiler split and is fine, but it is why I put the next engine ruling in the same review as each compiler one.
- **Two process slips of mine, both corrected:** a builder ran a ruling on the wrong model once (0.3.30, Sonnet where Opus was ruled; harmless that time), and I amended a ruling after the builder had committed it (`6947aed`, restored 2026-12-04). The README ask that rode on it is carried into `ENGINE-2026-12-04-eb69afd.md` item 6.

## What the game does not show (honest limits)
- All ten games run to the 60-turn cap. Dáin was cast in 0 of 10, Konda 0 of 10, Vrondiss 1, Frodo 6 (the builder's counts, from the log). Nothing was rejected, so no card blocked them; the likely reason is that random players rarely hold 5–7 mana together. This was not measured.
- Of each 100-card deck, 60–64 cards are stand-in basics. The test is plumbing: do the compiler's cards and the engine's rules hold together for a whole game. It says nothing about the decks' strength.

## What comes next (the roadmap's order, with my proposal)
Milestone 3 ("your decks play") has 226 distinct non-basic deck cards still unsupported across all four decks (174 across Dáin, Frodo and Vrondiss, the three the compiler's triage covered at `cb453d1`; the lists share some cards). By the ordering rule (structural pieces first, then block frequency, deck cards breaking ties) my proposed order for the engine:
1. **Multi-type cards** (Artifact Land, Artifact Creature): structural, about 1,600 Commander-legal cards, and Ancient Den is in two of your decks.
2. **New trigger events** (cast, becomes tapped, becomes target, dealt damage…): blocks 25 deck cards, the biggest single gap. Then **computed amounts** still missing (X, "this way", "that much": 22 cards) and **keywords** (shroud, unblockable, protection, 19 cards).
3. Cheap ones in between: entry effects beyond "unless you control" (6 cards, all unblocked by that one gap) and attach/token as a triggered effect.
The compiler follows each engine slice, as in milestone 1.

**Decision for you:** milestone 2 (bot v1 + the headless runner, a new builder and repo, `mtg-play`) can run beside milestone 3 once you create the repo. Starting it soon makes every later game test meaningful, because it is what makes the commanders actually get cast. Or I continue with milestone 3 engine slices only and the bot waits. I recommend starting the bot builder now: it needs nothing from the engine that isn't already shipped (the DLL is in the checker relay).

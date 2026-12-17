# Milestone 3 plan: "Your decks play" (draft, 2026-12-17; the user's three choices added the same day)

**Status: planning only.** Nothing here is a ruling and nothing is in "Next 3 slices". Work on it starts only on the user's go after milestone 2 (START §10.8). Asked for by the user on 2026-12-17 ("pre planning on milestone three").

**In plain terms:** 165 cards across your four decks still can't be played. This plan builds them in seven engine batches, each followed by the compiler teaching itself the new cards, then one small slice that makes the engine's own tests refuse any stand-in land. That is 14 builder slices, with one Play slice after batch 6 that brings the bots' re-run and the next screen step, so a simple playable app is ready before the milestone ends (it plays the full decks only after one more update at the end, which waits for your word). Four engine slices stop first for a written design check because they touch the risky rules areas. Batches 7 and 8 are re-planned once batch 4 is done, as `card-push-plan.md` already says.

## Finish line (ROADMAP, unchanged)
Deck lines **Dain 79/79, Frodo 76/76, Vrondiss 77/77, Slow Samurai 73/73** non-basic, and seeded 4-player games with the four decks run to the end with nothing unsupported, in engine CI.
Today (compiler `cfe9a2f`, engine pin 0.3.38): Dain 40, Frodo 33, Samurai 27, Vrondiss 30; 165 distinct cards blocked, every one by an engine gap (no compiler-only blockers).

## Slices, in order
Card counts from `tools/card_push_plan.py` logic on compiler `cfe9a2f`'s triage (D/F/S/V = Dain, Frodo, Samurai, Vrondiss; a card counts once all its labelled gaps are built). Models by START §10.1; "walkthrough" = stop for the reviewer's go-ahead before code. Within every batch, Vrondiss combo pieces go first (user, 2026-12-04).

| # | Slice | Repo | Model | Walkthrough | Cards (D/F/S/V) | Goal and pass bar |
|---|---|---|---|---|---|---|
| E4 | Batch 4: damage and rules changes | engine | Opus (damage replacement) | yes | 19 (6/7/5/3) | Damage replacement (Torbran, Worship), static rules changes (Silence, Rule of Law, Reliquary Tower), attack taxes (Ghostly Prison, Norn's Annex), damage targets. Pass: each card's behaviour pinned by a CR-cited test, both-orders tests for 616.1, gate 1 green. Includes the 4 cards left over from batches 1–3 (Blade of Selves, The Reaver Cleaver, Thorin Mountain-king, Lorehold Archivist). Walkthrough includes engine O-26 (616.1f for every non-entry event; milestone 2 audit) |
| C4 | Batch 4 compiler half | compiler | Sonnet | no | — | Re-pin to E4's engine; the 19 cards compile as supported. Pass: deck lines rise by the cards that compile, coverage delta reported, CI green |
| E5 | Batch 5: amounts and "if you do" | engine | Opus (DSL schema: computed amounts) | yes | 32 (5/9/11/9) | Computed amounts (O-27: X, "that much", counts), "if you do"/"if you don't" and multi-effect triggers (O-31), counted and subtype statics. Pass as E4, plus a Vrondiss loop test: Scourge of Valkas + Dragon Tempest run a long optional trigger chain within the fuzz time budget and the game ends cleanly when players die (ROADMAP milestone 3 note) |
| C5 | Batch 5 compiler half | compiler | Sonnet | no | — | As C4 |
| E6a | Batch 6a: zones, costs, activations | engine | Sonnet unless its ruling finds a §10.1 area (decision 1) | skip | 31 (7/9/5/11) | Zone returns and blinks (Cloudshift, Banishing Light), additional costs, new activated costs and effects, destroying noncreature permanents, scry/draw/discard. Carries O-50 (every legal target for activations), O-36 if a return needs a delayed trigger |
| E6b | Batch 6b: spell effects that last, dice | engine | Opus (layers; dice tables are a schema shape) | yes | 13 (0/4/0/9) | "Until end of turn" effects from spells (Heroic Intervention, Flawless Maneuver, Brave the Elements), dice results tables and modifiers (O-32) |
| C6 | Batch 6 compiler half (6a + 6b) | compiler | Sonnet | no | — | As C4, one re-pin for both halves (decision 2) |
| P6 | Play: re-pin, bot re-run, UI-3 | play | Sonnet | skip | — | Re-pin to C6's engine and decks; bot v1 re-measured on 1,000 fresh seeded games with the fuller decks (win rate and slow-game share reported, against milestone 2's numbers); UI-3, one-click start in its own window, so the app starts on Windows without a terminal. Pass: CI green on Windows and Linux, replays match, win rate **and slow-game share** in the report, **plus two or three plain-language summaries of whole games** (who won, how, the turn it ended; milestone 2 audit) (decision 3) |
| E7a | Batch 7a: cost changes, tokens from abilities | engine | Sonnet, Opus if the ruling finds cost changes reach the staged cast's pause points | skip unless Opus | 23 (6/2/11/6) | Cost modifiers rest (coloured reductions, {X}, alternatives), tokens from activated abilities and spells, tap/untap, players sacrificing, "unless pays". Carries R-7's rest and L2 (restricted mana, Fíli and Kíli) |
| E7b | Batch 7b: library, search, targets | engine | Sonnet unless its ruling finds a §10.1 area | skip | 23 (5/7/9/4) | Top of library, library search (O-21 gaps, with Play's "search found nothing" signal), counters on chosen targets, effect conditions, "shares a type or colour" |
| C7 | Batch 7 compiler half (7a + 7b) | compiler | Sonnet | no | — | As C4 |
| E8 | Batch 8: Auras, modes, sagas, planeswalkers, the rest | engine | Opus part (Auras O-10/O-1, modes, token copies, type change O-38); Sonnet part (sagas, classes, planeswalkers, monarch, storied) | Opus part yes (Aura walkthrough already reviewed: update only) | 24 (10/5/5/5) | The last gaps. Likely two slices; split at the re-plan after E4 |
| C8 | Batch 8 compiler half | compiler | Sonnet | no | — | Deck lines reach 79/76/77/73 |
| F | Finish check | engine | Sonnet | skip | — | Vendor the final relayed decks; the deck game test fails on any stand-in land; seeds 0–9 run to the end in CI. Then the reviewer's one-page milestone review (user approves, Second Opinion checks) |

Card totals check: D 39, F 43, S 46, V 47 = each deck's missing count.

## Dependencies
- **Before E4 (user, 2026-12-17):** the user runs a separate audit once milestone 2 is done and before milestone 3 starts; this plan may change with its findings.
- **Order (decision 2):** E4, C4, E5, C5, E6a, E6b, C6, P6, E7a, E7b, C7, E8, C8, F. Each compiler step comes right after its own engine batch and **before the next engine batch starts**. It cannot come before its own batch: the compiler reads engine support only from the engine's vendored manifest (compiler C3) and never guesses (C4), so a card compiles as supported only once the engine that plays it is released. What the next engine batch gets from it: the fresh triage its ruling is drafted from, and the newest relayed decks its deck game tests run.
- Engine batches run in the order above: later ones reuse earlier pieces (dice results and {X} costs need E5's computed amounts).
- **Re-plan E7a–E8 after E4 merges** from a fresh compiler triage (card-push-plan rule); labels are hand judgement, so some cards may move and a few may still need compiler patterns after their engine batch.
- F needs C8. The milestone review needs F.
- P6 follows C6 (it needs both the engine and the decks of batch 6) and rides its re-pin on UI-3, as START §10.4 asks. It can run beside E7a: different builders and repos.
- **Play at the milestone's end:** P6 plays on batch 6's engine. For the app to play the full decks when the milestone ends, Play needs one more re-pin after C8. §10.4 allows that only when the user asks for a build to play, so it is not scheduled; it needs the user's word at that point.

## Carried open items placed in milestone 3
- **Ride along with E4** (small, from the 2026-12-17 status "carried into the next engine ruling"): Play O-8 (mana-ability flag), Play O-23 (equip loop guard), compiler findings Mox Jasper `activateIf` in the checker and Sun-Spider's extra main phase (`GoToMainFor`), card-text N1 and N2, Treasure doc fixes N4–N6, engine O-35 (615.12 "can't be prevented") and O-13 (chosen-target `instead`) where batch 4's damage work meets them. **Carried and in E4's walkthrough (milestone 2 audit, 2026-12-17):** engine O-26, 616.1f for every non-entry event (closed for entry events in 0.3.38, D71); batch 4's damage replacements meet it. **E4's ruling must say whether O-13 is in the walkthrough or out**, with the reason.
- **E5:** O-27, O-31. **E6a:** O-50, O-36. **E6b:** O-32. **E7a:** R-7 rest, L2. **E7b:** engine O-21, Play O-21. **E8:** R-3 / O-10, O-1, O-38 (Kindred, multi-type tokens).
- **Not milestone 3:** F1 (combat preview speed: with the first Play slice that needs faster games), O-40 (ten poison: no poison card in the decks), O-2, O-9, O-12, R-8 (milestone 4), R-9, R-11, deck legality (milestone 5).

## The user's decisions (2026-12-17, from the Second Opinion)
1. **Models:** Opus only where a batch adds a new kind of rule, with one condition: any batch touching replacement, layers, copy, pause/resume, decision types or the DSL schema stays on Opus (START §10.1). Each batch's ruling names the area it touches, or says it touches none.
2. **Compiler steps:** one per batch (five; 6a+6b and 7a+7b share one), each scheduled before the engine slices that need it (Dependencies above).
3. **Play:** one slice after batch 6, with the next screen step (P6), because the user wants a simple playable app ready when milestone 3 ends.

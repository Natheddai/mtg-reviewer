# Compiler ruling C15: Crown of Gondor, Leonardo, and a check on Mask of Memory

Date: 2026-12-26 · **Builder model: Sonnet. Reviewer model: Sonnet.**
One slice. Advances: ROADMAP milestone 3. No walkthrough (compiler only). Tests, card scripts and report: `CHECKLIST.md` (this folder).

**In plain terms:** the compiler learns Crown of Gondor and Leonardo, taking the decks from 296 to 298 of 305, and checks Mask of Memory in a real game. Cost: one build and one review. What could go wrong: a card that loads but does nothing, or does too much. Nothing is needed from you.

## When it starts
After Sir has the 0.8.0 test build. Pin engine **0.3.78, DSL 0.47** (engine PR 55): `relay/engine-contract-0.3.78/` and `relay/engine-checkcard-0.3.78/`.

## Cards. Expected: Dain 76/79, Frodo 75/76, Slow Samurai 72/73, Vrondiss 75/77 = **298/305**

| Card | Forms (`COMPILER_README.md`, "Engine 0.3.77") | Risk to check |
|---|---|---|
| **Crown of Gondor** (S) | `becomeMonarch`, `noMonarch`, equip `costModifier` with `ifMonarch` | the bonus counts creatures of the equipped creature's controller only as the text says "you control" (the Crown's controller); monarch only if there is none, and only from a legendary creature of yours; equip costs {1} while you are the monarch, else {4} |
| **Leonardo, Sewer Samurai** (S) | `sneak`, `castFromGraveyard` with `during`, `withCounter` | your turn only; creature spells with power or toughness 1 or less; the finality counter only on a creature cast this way; sneak's timing and cost as the engine ruling says |

**Mask of Memory** (F): the compiler on `main` already writes the form engine 0.3.78 asks for (the trigger is the Mask's own). Change nothing unless the output differs. Add its card script: draw two then discard one, optional, combat damage to a player only; and if a helper card can give the equipped creature to another player, the Mask's controller draws (CR 603.3a).

## For the slice
Rules and readings are the engine ruling's (`ENGINE-2026-12-25-monarch-sneak.md`) and its review's. Don't re-decide them. Start from the `shapes` examples `monarch-crown-of-gondor` and `sneak-leonardo-sewer-samurai`. Run the pinned checker on a hand-written DSL before writing a reader (C3, C4). Before-and-after comparison covers every card, for the re-pin alone and for the slice.

## Done when
Both cards are fully supported or named with the missing shape, Mask's script passes and can fail, no card is lost, deck counts are reported against the expected ones, and CI is green.

## Readings for the user
None new.

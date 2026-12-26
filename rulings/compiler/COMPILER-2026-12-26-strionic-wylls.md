# Compiler ruling C16: Strionic Resonator and Wyll's Reversal

Date: 2026-12-26 · **Builder model: Sonnet. Reviewer model: Sonnet.**
One slice. Advances: ROADMAP milestone 3. No walkthrough (compiler only). Tests, card scripts and report: `CHECKLIST.md` (this folder).

**In plain terms:** the compiler learns the two cards that copy or redirect things waiting to resolve, taking the decks from 298 to 300 of 305. Cost: one build and one review. What could go wrong: a card that loads but does nothing, or does too much. Nothing is needed from you.

## When it starts
After C15 (compiler PR 31) is merged. Engine 0.3.79 is merged and in `relay/`: pin it (DSL 0.48), `relay/engine-contract-0.3.79/` and `relay/engine-checkcard-0.3.79/`.

## Cards. Expected: Dain 76/79, Frodo 76/76, Slow Samurai 72/73, Vrondiss 76/77 = **300/305**

| Card | Forms (`COMPILER_README.md`, "Engine 0.3.79") | Risk to check |
|---|---|---|
| **Strionic Resonator** (F) | `copyTriggeredAbility` | a triggered ability **you control** only, not an activated one and not a spell; new targets optional; {2} and {T} |
| **Wyll's Reversal** (V) | `rollForNewTargets`, `chooseNewTargets` | only a spell or ability with a target; the result is the d20 plus the greatest power **you** control, 0 with no creature; 1 to 14: new targets only; 15 or more: new targets, then a copy, with new targets for the copy |

## For the slice
Rules and readings are the engine ruling's (`ENGINE-2026-12-26-stack-copies.md`) and its review's. Don't re-decide them. Start from the `shapes` examples `stackcopy-strionic-resonator` and `stackcopy-wylls-reversal`. Run the pinned checker on a hand-written DSL before writing a reader (C3, C4). Before-and-after comparison covers every card, for the re-pin alone and for the slice. Chaos Dragon is not in this engine version: it stays unsupported.

## Done when
Both cards are fully supported or named with the missing shape, both scripts pass and can fail, no card is lost, deck counts are reported against the expected ones, and CI is green.

## Readings for the user
None new.

# Compiler ruling C17: Chaos Dragon

Date: 2026-12-26 · **Builder model: Sonnet. Reviewer model: Sonnet.**
One slice. Advances: ROADMAP milestone 3. No walkthrough (compiler only). Tests, card scripts and report: `CHECKLIST.md` (this folder).

**In plain terms:** the compiler learns Chaos Dragon, taking the decks from 300 to 301 of 305, and every card that must attack each combat. It also mends three cards that can't return a planeswalker though they should. Cost: one build and one review. What could go wrong: a card that loads but does nothing. Nothing is needed from you.

## When it starts
After C16 is merged. Pin engine 0.3.80 (DSL 0.49): `relay/engine-contract-0.3.80/` and `relay/engine-checkcard-0.3.80/`.
**If engine slice 11 (Summon: Yojimbo) is merged by then,** pin that version instead and take Yojimbo too, by its section in `COMPILER_README.md`: one re-pin for two engine slices, as the user asked.

## Cards. Expected: Dain 76/79, Frodo 76/76, Slow Samurai 72/73, Vrondiss 77/77 = **301/305** (302 with Yojimbo, Slow Samurai 73/73)

| Card | Forms (`COMPILER_README.md`, "Engine 0.3.80") | Risk to check |
|---|---|---|
| **Chaos Dragon** (V) | `attacksIfAble`; `rollToBarAttacks` (`rollDice` for each player, then `cantAttack` with `highestRollingOpponents`) | **your** combat only; every player rolls one d20, you too; only opponents with the highest result, all that tie; also their planeswalkers; this combat only; it must attack someone else if it can |
| **"This creature attacks each combat if able"** on other cards | `attacksIfAble`, on the card itself only, without a condition | not "attacks each combat if able" given to another creature or a group, nor "each turn", nor with "unless" or "as long as": refuse those |
| Elvish Regrower, Golgari Findbroker, Dundoolin Weaver | "permanent card" also means a **planeswalker** card (110.4a) | instants and sorceries stay illegal |

**The third row.** `graveyard_card` in `batch6.py` lists Artifact, Creature, Enchantment and Land, and takes only what the manifest's old top-level `cardTypes` holds, where Planeswalker is missing. The list that counts is `v06.selector.fields.types.values`, with Planeswalker since 0.30. The engine's checker passes all five in an activated ability (probed on 0.3.80); check the trigger form of these cards. Look for other readers of "permanent card" with the same four.

## For the slice
Rules and readings are the engine ruling's (`ENGINE-2026-12-26-chaos-dragon-wording.md`) and its review's. Don't re-decide them. The `shapes` examples `attackduty-*` are not in the relay: write from `COMPILER_README.md`'s wording (the review compares with the engine's files). Run the pinned checker on a hand-written DSL before writing a reader (C3, C4). Before-and-after comparison covers every card, for the re-pin alone and for the slice. The engine rewrote the text of 40 supported cards in 0.3.80: a test that compares its words may change, a card's behaviour may not.

**From the user's list of 10 wrong cards,** checked in card status `2f82561`: Vivien's Jaguar, Agony Warp and Mycoid Shepherd are refused as asked, and the text check runs in CI. Only the third row above is left.

## Done when
Chaos Dragon is fully supported or named with the missing shape, its script passes and can fail, the three cards can choose a planeswalker card and not an instant, no card is lost, deck counts are reported against the expected ones, and CI is green.

## Readings for the user
None new.

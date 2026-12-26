# Compiler ruling C18: Summon: Yojimbo and Lorehold Archivist

Date: 2026-12-26 · **Builder model: Sonnet. Reviewer model: Sonnet.**
One slice. Advances: ROADMAP milestone 3, its last two cards. No walkthrough (compiler only). Tests, card scripts and report: `CHECKLIST.md` (this folder).

**In plain terms:** the compiler learns Sagas and creatures that carry a spell, taking the decks from 301 to 303 of 305, the finish line. Cost: one build and one review. What could go wrong: a card that loads but does nothing, or a Saga whose chapters are read in the wrong order. Nothing is needed from you.

## When it starts
After C17 (Chaos Dragon) **and** engine slice 12 (`ENGINE-2026-12-26-prepared.md`) are merged: one re-pin for engine slices 11 and 12, as the user asked. Pin slice 12's version, from `relay/engine-contract-<version>/` and `relay/engine-checkcard-<version>/` (STATUS names it).
**If C17 took Yojimbo already,** only its script and counts are checked here. **If slice 12 is late or drops its card,** do Yojimbo alone on engine 0.3.81 (302 of 305).

## Cards. Expected: Dain 77/79, Frodo 76/76, Slow Samurai 73/73, Vrondiss 77/77 = **303/305**
The two left are Mountain Stronghold and Cathedral of Serra, which stay basic lands (user).

| Card | Forms (`COMPILER_README.md`) | Risk to check |
|---|---|---|
| **Summon: Yojimbo** (S) | "Engine 0.3.81": `chapter`; `exileOpponentsArtifactEnchantmentOrTappedCreature`; `attackCostUntilYourNextTurn`; the amount `opponentsWhoControl` | I: "an opponent controls" goes with all three kinds, "tapped" with the creature only. II and III are one ability with two numbers, and each adds its own {2}. IV counts opponents, not creatures; power exactly 4 counts. Vigilance stands after the chapters and is no part of IV |
| **Lorehold Archivist** (D) | slice 12's section: layout `prepare`, "becomes prepared", the graveyard count, Restore Relic | **your** upkeep; three or more cards, an artifact creature counted once; both halves compiled or the card refused whole; mana value 3 and the colours from the card data; the token copies the exiled card |

**Sagas in general.** 237 legal cards have chapters.
- Read "I — ", "II, III — " and so on for any Saga whose chapter effects are triggered-ability effects already supported. The numbers must run 1, 2, 3, ... without a gap, else refuse.
- The reminder text in brackets is dropped, and nothing is written for the lore counters or the sacrifice: they come with the subtype. Check that "Sacrifice after IV" names the last chapter; if it doesn't, refuse.
- Refused by name: read ahead, a Saga with another face, any text that adds, removes or counts lore counters, a chapter effect with a residue. One chapter not read means the whole card is refused (C4).

**`prepare` in general.** 67 cards. Take those whose creature and spell are both supported and whose way to become prepared is in the manifest. The others stay refused, now by the missing shape and not by the layout (compiler O-5).

## For the slice
Rules and readings are the engine rulings' (`ENGINE-2026-12-25-classes-dice-sagas.md` row 4, `ENGINE-2026-12-26-prepared.md`) and their reviews'. Don't re-decide them. The engine's shape files are not in the relay: write from `COMPILER_README.md` (the review compares with the engine's files). Run the pinned checker on a hand-written DSL before writing a reader (C3, C4). Before-and-after comparison covers every card, for the re-pin alone and for the slice.

**In the card scripts:** Yojimbo over four of your turns, with the attack tax paid once and not paid once, and an opponent without a creature of power 4 beside one with; Archivist with two and with three cards in the graveyard, the copy cast, then prepared again a turn later.

## Done when
Both cards are fully supported or named with the missing shape, both scripts pass and can fail, every newly supported Saga and prepared creature is listed in the report, no card is lost, deck counts are reported against the expected ones, and CI is green.

## Readings for the user
None new.

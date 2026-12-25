# Compiler ruling C14: the sixteen deck cards waiting on engine 0.3.76

Date: 2026-12-25 · **Builder model: Sonnet. Reviewer model: Sonnet.**
Two slices, **C14a** then **C14b**. Each has its own branch, pull request, build session and review session.
Advances: ROADMAP milestone 3. No walkthrough (compiler only).
Tests, card scripts and report: `CHECKLIST.md` (this folder).

**In plain terms:** teaches the compiler the 16 cards in your decks that the engine can now play (17 deck lines), taking the decks from 279 to 296 of 305. Cost: two builds and two reviews. What could go wrong: a card that loads but does nothing, or does too much. Nothing is needed from you.

## Order
- **C14a** starts now, from compiler `main` after C13. It moves the pin to **engine 0.3.76, DSL 0.46** (`relay/engine-contract-0.3.76/`, `relay/engine-checkcard-0.3.76/`).
- **C14b** starts when C14a is merged, on the same pin. Don't move to a newer engine even if the relay has one.

## C14a: 8 cards. Expected: Dain 76/79, Frodo 74/76, Slow Samurai 67/73, Vrondiss 71/77 = **288/305**

| Card (decks) | Forms (`COMPILER_README.md`) | Risk to check |
|---|---|---|
| **Helm of the Host** (D, F) | 0.3.70 `copyPermanent` | equipped creature only; the copy isn't legendary; its haste is not part of what is copied |
| **Cadric, Soul Kindler** (D) | 0.3.70 `copyPermanent`, `noLegendRule` | pay {1} only for another nontoken legendary permanent; sacrifice at the next end step; no legend rule for your tokens only |
| **Dáin Ironfoot** (D) | 0.3.71 `whenCreated`, `equippedAttackersGain` | the Axe attaches to a creature you control; only equipped attackers get double strike |
| **Dwarven Vigilantes** (D) | 0.3.71 `damageThenNoCombatDamage` | optional; no combat damage only if it dealt the damage |
| **Glóin, Dwarf Emissary** (D) | 0.3.71 historic, `oncePerTurn`, `goad` | once each turn; the Treasure is the cost of goad |
| **Taurean Mauler** (V) | 0.3.72 `changeling` | an opponent's spell only; optional |
| **Rhythm of the Wild** (V) | 0.3.72 `cantBeCountered`, `riot` with `"token": false` | your creature spells only; tokens get no riot |
| **Sensei Golden-Tail** (S) | 0.3.72 `markGrantBecome` | sorcery timing; bushido and Samurai stay after the turn ends |

Also in C14a:
- The pin turns planeswalkers on. **Norn's Annex, Sphere of Safety, Baird and Archon of Absolution** must say `"defender": "youOrPlaneswalkers"`. Ghostly Prison stays `"you"`. See compiler O-30 and O-31.
- Two checks the C13 review found missing. Konda's Banner: an opposing creature that shares a creature type gets no bonus. Depala: tapping another creature of yours does nothing. Each must fail when the card is changed that way.

## C14b: 8 cards. Expected: Dain 76/79, Frodo 75/76, Slow Samurai 70/73, Vrondiss 75/77 = **296/305**

| Card (decks) | Forms | Risk to check |
|---|---|---|
| **The Wandering Emperor** (S) | 0.3.73 loyalty, 0.3.74 `loyaltyAtInstantSpeed` | instant speed only the turn it entered; "up to one"; only a tapped creature is exiled |
| **The Eternal Wanderer** (S) | 0.3.73 loyalty, 0.3.74 `attackLimit` | one attacker on it only; the exiled card returns at its owner's next end step; each player keeps one creature |
| **Banishing Slash** (S) | 0.3.74 `destroyUpToOneThenToken` | only a tapped creature; the token needs an artifact and an enchantment |
| **Druid of Purification** (V) | 0.3.74 `destroyChosenByEachPlayer` | each player chooses only what the Druid's controller doesn't control |
| **Barbarian Class** (V) | 0.3.75 `classLevel`, `extraDice` | each level's ability works only from that level; level up at sorcery speed |
| **Underdark Rift** (V) | 0.3.75 `rollThenPutBeneath`, `exileSelfCost` | the card goes beneath exactly that many cards; sorcery timing; the Rift is exiled as a cost |
| **Mystic Forge** (F) | 0.3.76 `seeTopCard`, `castFromTop` | artifact or colorless spells only, never a land; only you see the top card |
| **Mosswort Bridge** (V) | 0.3.76 `hideaway`, `playExiledIfTotalPower` | total power below the number does nothing; the exiled card is face down and hidden from opponents |

## For both slices
Rules and readings are the engine rulings' (`rulings/engine/` of 2026-12-24 and 12-25) and their reviews. Don't re-decide them. The relay's `COMPILER_README.md` names each form and what is refused. Read the forms from the manifest and the `shapes` examples.

Hand-write each card's whole DSL and run the pinned checker before writing a reader. A card the checker refuses stays unsupported: name the missing shape in the report (C3, C4). Passing the checker does not show the effect happens, so each risk above needs a card-script check that can fail. A new word or selector can change older cards: the before-and-after comparison covers every card.

## Done when
Each slice: every card in its table is fully supported or named in the report with its missing shape, no card is lost, the deck counts are reported against the expected ones, and CI is green.

## Readings for the user
None new. Each case is settled by a rule number, a Wizards ruling, or a reading already agreed.

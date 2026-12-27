# Engine ruling: Chaos Dragon, and the last wrong card wording

Date: 2026-12-26 · **Builder model: Opus. Reviewer model: Opus** (the attack declaration, the DSL schema). **This page is also the walkthrough:** no second one and no stop before code. Written against PR 56's head `e79fe5b` (0.3.79). Where the code contradicts it, stop and say so.
Advances: ROADMAP milestone 3, slice 10b of `notes/engine-order.md`. Tests, random games, process and report: `notes/engine-slice-checklist.md`.

**In plain terms:** Chaos Dragon (Vrondiss) must attack each combat, but not the players who rolled highest. Then the sentences the engine shows a player are put right for the 35 cards where they still say the wrong thing. Those cards already play correctly; only the words are wrong. What could go wrong: the Dragon is forced at a player it may not attack, or a corrected sentence breaks another card's.

**One build session.** Both parts fit: the wording is five small places in one file. **General** (text search, from the slice 10 ruling): 124 Commander-legal cards attack each combat or turn if able. Only Chaos Dragon says "each player rolls".

## Order of work
| # | What | CR |
|---|---|---|
| 1 | "Attacks each combat if able", on a card (a static), beside goad | 508.1d |
| 2 | Every player rolls; the results are compared; "can't attack those players or planeswalkers they control this combat"; **Chaos Dragon** whole | 508.1c, 706.4 |
| 3 | The wording (below) | none: text only |

**Drop first: row 3's "Two-part cards" line, then row 3 whole** (then with slice 11). It must be done before the soft release. Rows 1 and 2 never drop.

## Chaos Dragon
Text: "Flying, haste. This creature attacks each combat if able. At the beginning of combat on your turn, each player rolls a d20. If one or more opponents had the highest result, this creature can't attack those players or planeswalkers they control this combat."

**Magic rules (exact)**
1. "Attacks each combat if able" is a requirement (508.1d). It counts beside goad: a goaded Dragon has more requirements, and the declaration must obey as many as possible. No player has to pay to attack. Tapped, or nobody it can attack: it stays home.
2. The trigger: at the beginning of combat on your turn, each combat. Every player still in the game rolls one d20, in turn order from the active player (101.4). Each roll is that player's own: their extra dice, their "whenever you roll" triggers.
3. The highest result is found over all players, you too. If you alone rolled highest: no restriction (Wizards 2021-07-23). Every opponent who has the highest result is barred; with a tie for the top, all of them, also when you are in the tie.
4. The Dragon can't attack those players, nor a planeswalker controlled by one of them as attackers are declared. A restriction beats a requirement (508.1c, 508.1d). If all opponents are barred it can't attack. It ends with this combat, and holds for this Dragon only: if it left and came back it is a new object (400.7).

**Design**
- **Requirement.** `MustAttack`, `RequirementsObeyed` and `CheckAttackRequirements` (`EngineGoad.cs`) return at once when `GoadedBy` is 0. Add the static there, and give the messages words that fit both ("is goaded" is wrong for the Dragon). It must work when granted to or lost by a creature, through the characteristics view (I21).
- **Restriction.** Asked in the one place that lists what a creature may attack, for players and for `AttackablePlaneswalkers` (`EnginePlaneswalkers.cs`), so that offers, suggestions and the check agree. `AttackablePlaneswalkers` is per player today and the restriction is per creature: filter per creature, don't change the shared list. `SharedPlaces` counts together: a Dragon that is barred is not one of the bound.
- **Rolls.** One ability, one roll after another, each a `DiceRolledEvent` with its own player; then the results are compared. The barred players are stated in an event (I3), stored for this combat like other "this combat" effects, on the object's id.
- **Player API** (minor, additive): the restriction shows in `AttackerOption` as fewer places; `MustAttack` is no longer only goad, so correct its description.

## The wording (the user's card check of 2026-12-23, point 7)
Measured at 0.3.79 by the reviewer: all 4,488 cards the compiler supports were described and compared with their printed text by script (targets, "other", "opponents" and about 50 more words). The check found about 75 wrong on 0.3.56; **35 are left.** Banishing Light, Buried Ruin, Argentum Armor and Duergar Hedge-Mage are right now.

| Kind | Cards | What it says | Should say |
|---|---|---|---|
| A spell that only destroys (`DestroyTargetCreature`, `Describe.cs` near 1317) | 7: Shatter, Smelt, Verdigris, Quiet Purity, Demystify, Vindicate, Desert Twister | "Destroy target creature" | artifact, enchantment or permanent, as the card |
| `"other": true` on "each" and on counts | 15: Bellowing Aegisaur, Supply Runners, The Falcon, Web-Warriors, Ridgescale Tusker, Thunderwolf Cavalry, Katara, Thalia's Lieutenant, Earth King's Lieutenant, Primeval Protector, Victory's Envoy, Borderland Behemoth, Boneclub Berserker, Living Lies of Loki, Tamiyo's Logbook | "each creature you control" | "each **other** creature you control" |
| Entering tapped with `scope: other` (near 969) | 5: Imposing Sovereign, Authority of the Consuls (Frodo), Urabrask the Hidden, Manglehorn, Kinjalli's Sunwing | "Imposing Sovereign enters tapped" | "Creatures your opponents control enter tapped" |
| Entering as a copy | 6: Clone, Stunt Double, Jwari Shapeshifter, Sculpting Steel, Copy Enchantment, Masterwork of Ingenuity (Dain) | "(an ability this text doesn't describe yet)" | the printed sentence, with "except" where it has one |
| "Create that many Treasure tokens" | 2: The Reaver Cleaver (Dain), Old Gnawbone | the same marker | the printed sentence |

- **Two-part cards.** For 21 adventure cards `describe` gives the creature's text only. Find out what a player sees when casting the other half (the choice, the stack). If it is missing or wrong there, put it right; if it is right, say so in the report.
- Words that differ but mean the same stay ("dies" for "is put into a graveyard from the battlefield", "a Zombie you control" for "this creature or another Zombie" on a Zombie).
- Fix the kind, not the card (I9). Then describe all supported cards at 0.3.79 and at the new version and read **every** difference: only these kinds may change. Give the number of changed cards in the report.
- Cards with shapes the compiler doesn't use yet can't be measured this way. Look at the marker list in `CardTextCoverageTests` and say what is left.

## Cases to test, beyond the checklist
| Case | Expected |
|---|---|
| Every tie: two opponents on top; you and one opponent; all four; you alone highest; one opponent alone | rule 3, each |
| All opponents barred; the Dragon tapped; only one opponent left and barred | it stays home, and the declaration without it is accepted |
| A goaded Dragon: the goader barred, the others barred | rules 1 and 4 |
| An attack tax on the only player it may attack | not forced to pay |
| A planeswalker of a barred player; one that changes sides after the roll | rule 4: judged as attackers are declared |
| A second combat phase in the turn; two Dragons with different results; the Dragon leaves and returns after the roll | rules 2 and 4 |
| A player who left before the roll; one who leaves after it | not rolled for; no crash |
| Another creature with "attacks each combat if able" beside "no more than one creature can attack" (D108) | one of them must, none by itself |
| Barbarian Class for one player only; a "whenever you roll" trigger of an opponent | rule 2 |
| One card of each wording kind, through the text a player sees when choosing or on the stack | the table |

**Ablations,** each failing by name: the restriction ignores planeswalkers; your own roll is left out of the comparison; only one of the tied opponents is barred; the requirement beats the restriction; the restriction outlives the combat.
**Random games** (counted, never 0 over the 1,000): a Dragon kept from a player; a creature that had to attack without being goaded. New cards must not take the only seed that covers an older case.

## No card lost, no slowdown
- All supported cards against 0.3.79: the same verdicts, and texts changed only as above. Check **after the last change of code**.
- 25 games without these cards: the same logs, and memory allocated no more than 0.5% above 0.3.79.

## Code map entries
`trigger beginningOfCombat`, `effect rollDice`, `static attackLimit`. By name: `MustAttack`, `RequirementsObeyed`, `CheckAttackRequirements`, `AttackablePlaneswalkers`, `SharedPlaces`, `RollDiceNow`, `EachNoun`, `ReplacementSentence`. `docs/INVARIANTS.md`: whole; most at stake I3, I9, I15, I21. `docs/DECISIONS.md`: D77, D105, D108, D116.

## Records
v0.48 ships with 0.3.79, so new words need a new DSL version (look again just before the push). DECISIONS, engine and PlayerApi: the next free numbers.

## For the Builder project
- **Compiler:** Chaos Dragon, form in `COMPILER_README.md` when merged. Also, seen while measuring: "target permanent card from your graveyard" (Dundoolin Weaver, Elvish Regrower, Golgari Findbroker) is written as artifact, creature, enchantment or land. Planeswalkers have worked since 0.3.73, and a planeswalker card is a permanent card (110.4a): add the type at the next compiler slice.
- **Play:** nothing new to ask. Bots must take the offered places, not all opponents.

## Readings for the user
Told to the user on 2026-12-26, no objection so far: if you tie with an opponent for the highest roll, that opponent did have the highest result, so the Dragon can't attack them. The card's own words say this ("if one or more opponents had the highest result"); no official card ruling mentions a tie.

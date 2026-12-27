# Engine ruling: Class levels, dice that are ignored, Sagas (Barbarian Class, Underdark Rift, Summon: Yojimbo)

Date: 2026-12-25 · **Builder model: Opus. Reviewer model: Opus** (replacement, combat costs, the DSL schema, a new state-based action). **This page is also the walkthrough:** no second one and no stop before code. Where the code contradicts it, stop and say so.
Advances: ROADMAP milestone 3, slice 6 of `notes/engine-order.md`. Read and probed at engine 0.3.74 (PR 51, DSL v0.46). Tests, random games, process and report: `notes/engine-slice-checklist.md`.

**Rows 0 to 3 are built and merged, 0.3.75 (`ENGINE-2026-12-25-7bafb22-review.md`). Open: row 4, Sagas with Summon: Yojimbo, as slice 11 by this page; where each part fits in the code: the last section of the engine's `reports/2026-12-25-b8fd9c6.md`.**

**Row 4 checked again on 2026-12-26 at 0.3.80 (PR 57): it still fits.** The rule numbers and the names in the code are right. What changed since this page was written:
- Base 0.3.80. DSL v0.49 is open: add to it, unless STATUS says the compiler took it. The next numbers: engine 0.3.81, PlayerApi 1.35.0, D118. Compare cards, texts and memory with 0.3.80, not 0.3.74.
- `LegalAttackers` now leaves out places a creature may not attack (`BarredFrom`, Chaos Dragon) and lines the prices up again with the places left. Yojimbo's tax goes through it.
- **One test owed from the review of PR 57,** and this tax is the place for it: a creature that may not attack one opponent, beside an attack tax that differs between opponents. Each place left shows its own price. Ablation: without `price = may.Select(...)` in `LegalAttackers` (`Engine.cs`), it fails; today nothing does.
- Rule 16, more exactly: a creature that must attack may stay home rather than pay only while there is no other player or planeswalker it could attack for free (Wizards 2025-06-06).

**In plain terms:** three deck cards (Vrondiss two, Slow Samurai one). Barbarian Class gains levels and lets you roll one more die and ignore the lowest; Underdark Rift puts a permanent some cards deep into its owner's library; Summon: Yojimbo is a Saga that is also a creature. What could go wrong: an ignored die that still counts for something, a Saga that is sacrificed too early, or a tax on attacks that never ends.

**One build session, a full one.** Each step below can merge without the next. **General:** 34 legal Classes, 237 Sagas (64 of them creatures), three cards that ignore the lowest roll.

## Order of work
| # | What | CR |
|---|---|---|
| 0 | The fault from the review of PR 51 (R1), a few lines | 800.4a |
| 1 | Ignored dice: "roll that many dice plus one and ignore the lowest" | 706.6, 614 |
| 2 | Class levels; **Barbarian Class** whole | 717 |
| 3 | **Underdark Rift** whole | 401.7, 903.9b |
| 4 | Sagas; **Summon: Yojimbo** whole | 715, 505.4, 704.5s |

**Drop first: row 4, whole** (done: now slice 11). Never half a Saga: the subtype stays refused by name until rows 505.4, 704.5s and the chapters all work. Then row 3. Rows 0 to 2 never drop. Myriad at a planeswalker is **not** here; it goes with Leonardo in slice 8.
Texts: `relay/engine-card-data-20261127/cards.jsonl`. Rulings: `python3 tools/card_rulings.py "<card>"`.

## Magic rules (exact)
**Dice**
1. Each such effect adds one die and ignores one more of the lowest: two Barbarian Classes, two more dice, the two lowest ignored (Wizards 2021-07-23). It is per instruction, not per die: "roll two d6" becomes three.
2. An ignored roll never happened (706.6): it is in no result, no sum, no trigger's "that much". One trigger for each instruction, as before. Vexing Puzzlebox gets counters for the kept die only (Wizards 2022-06-10; owed since E10).
3. "You": the roller controls the Class. Another player's roll isn't changed. A tie for the lowest is a choice between equal dice: nothing to ask.

**Class**
4. Level 1 without anything on it; the level is a designation, not a counter and not copied (717.2b): a copy, or the card returned, is level 1. It stays when the controller changes.
5. "{1}{R}: Level 2" can be activated only at level 1, "{2}{R}: Level 3" only at level 2, as a sorcery (717.2a). It uses the stack; the level changes as it resolves, and not if the Class is gone.
6. The top ability is always there; the others from their level on, and lower ones stay.
7. Level 2: one target creature you control gets both +2/+0 and menace until end of turn. Untargetable or gone: neither (608.2b). A roll during another ability's resolution: the trigger waits until a player would get priority.

**Underdark Rift**
8. Mana, tapping and exiling the land are all costs. Only as a sorcery. The target is chosen before the roll; with an illegal target there is no roll (608.2b).
9. X is the result, so with Barbarian Class the better of two. Exactly X cards stay above it; with fewer than X cards in the library it goes to the bottom (401.7; Wizards 2021-07-23). It is its **owner's** library. A token goes there and ceases to exist. A commander's owner may put it into the command zone instead (903.9b). Indestructible doesn't help. It isn't "dies".

**Sagas**
10. It enters with one lore counter (715.3a), which triggers chapter I. As your precombat main phase begins, one more on each Saga you control that has chapters (505.4): no stack, before anyone acts, so chapters and "at the beginning of your first main phase" go on the stack together, in the order you choose.
11. A chapter triggers when lore counters are put on it, however that happens (proliferate too), and their number goes from below N to N or more (715.2b). From 1 to 3 triggers II and III. Taking counters off triggers nothing.
12. Sacrificed by its controller as a state-based action when it has as many as its last chapter, unless a chapter ability of **this** Saga has triggered and not yet left the stack; waiting to be put there counts (704.5s). Any chapter, not only the last. Countered, or removed for want of a target, has left. Not destroyed.
13. With no chapter abilities (it lost all abilities) it gets no counter and isn't sacrificed (Wizards 2025-06-06).

**Summon: Yojimbo**
14. A 5/5 creature with vigilance the whole time; it can attack, die, be stolen. Its new controller puts the counters on, and "you" is then that player.
15. I: "an opponent controls" is said of all three kinds. Tapped is checked again on resolution.
16. II and III: until **your** next turn begins (an extra turn too), also when Yojimbo is gone. Every creature, also those that enter later (611.2c). Attacks on **you** only: your planeswalkers can be attacked for free. Two at once add up, and both add to Ghostly Prison. A creature that must attack may stay home rather than pay (508.1d).
17. IV: X is counted once, on resolution: opponents, not creatures; power 4 or more, tapped or not.

## Design
- **Row 0.** `RunEachPlayerChoice` takes "this player has a creature that was chosen" for "answered". Keep for whom each was chosen. The failing test: `notes/planeswalker-cards-review-probes.cs.txt`. The Eternal Wanderer's [−4]; player 1 controls a creature of player 2 and it is chosen for 1; while player 2 is asked about, 1 leaves. Today 2 keeps only that one, unasked; right: the question about 2 is asked again, and both stay.
- **Row 1.** One place rolls, `RollDiceNow`; the mana path uses it too. Count the statics of the roller (a rule static, players "you"; the general word is a number to add and the same number of lowest to ignore), roll them all from the stream, and state the **kept** dice in `DiceRolledEvent.Results` in the order rolled, the others in a new optional list, left out when empty, so older logs keep their bytes. Then `DiceResultOf`, results tables, triggers and views are right without a change. `CardDatabase` says whether any card has such a static, as for `AnyExtraTrigger`.
- **Row 2.** The level is a field of the permanent beside `GoadedBy` (left out at 1), changed by one event, new with a new object. A level bar is an ability kind of its own in the file (cost, number, abilities). Lower it to: an activated ability, sorcery timing, "only at level N−1", with the effect "becomes level N"; and for each of its abilities a least level. Read that where `IfChosen` is read (`EffectiveTriggers`) for triggers, and as a static condition beside `enteredThisTurn` for statics. No grant and no layer is needed: an ability that isn't there yet is not in the lists. The level-2 trigger is a whole shape whose two effects share one target (`Shape.SharesTarget`, 0.3.74, today only for activated abilities; the triggered path refuses "more than 1 chosen target").
- **Row 3.** A cost "exile this" beside `sacrifice` (**probed:** no such cost today), for a permanent on the battlefield. A list: roll, then move the target, with the amount `diceResult` (**probed:** a list "roll, then gain that much life" passes). A target of an activated ability with a card-type list goes through `TargetQuality`, as the Wanderer's [+1] does. The place: `ObjectMovedZoneEvent.InsertLibraryTop` is top or bottom; add an optional number of cards to leave above, left out when null, stated by the engine after the replacements (I3, I4). `Effects.cs` clears `InsertLibraryTop` when a commander goes to the command zone: clear the new field there too.
- **Row 4.** Loyalty shows the way: the entering counter is lowered at load into a self entry, so a token copy finds it; `lore` stays refused in ordinary "put a counter" words. The turn-based action goes in `GoToStep`, after the step's event and **before** `FireStepTriggers`. A chapter is a trigger event with a number, detected where a permanent enters and where lore counters change, from the count before and after. "II, III" is two triggers. For 704.5s read queued triggers and the stack for this object **and** its chapter mark, not its name; look at it only when the database has a Saga (as `AnyPlaneswalker`).
- **Yojimbo's tax** is about a player, not a permanent: a list of costs on the player with whose turn ends it, removed by the applier as that turn begins (`Goad.EndingMarks` does the same for marks). `AttackCostOf` adds it, never for a planeswalker. Then the declaration, the payment, goad and Play's `AttackCosts` need nothing.
- **Chapter IV** needs one new count: opponents who control something that matches. `stats` is allowed in an effect's count since D99.
- **Player API** (minor, additive): `PermanentView.Level` when above 1; the ignored dice where a roll is shown; the tax on a player's view (amount, until whose turn). Lore counters show as named counters already. Nothing new is asked.
- **Text:** "{1}{R}: Level 2", each level's abilities under it; chapters as "I — ...", "II, III — ...".

## Cases to test, beyond the checklist
| Case | Expected |
|---|---|
| Vrondiss, Rage of Ancients and Vexing Puzzlebox with one and with two Classes; an opponent rolls | one trigger each; the kept die only; two more dice; unchanged |
| A roll of several dice, a results table, a roll for mana | the lowest of all ignored; the row of the kept die; no crash while paying |
| Level 3 at level 1; level 2 twice; a response removes the Class; stolen, copied, flickered | refused; refused; nothing; keeps its level, 1, 1 |
| The level-2 target gone in response; no creature | neither part; no ability on the stack |
| Level 3, then a creature enters; the Class leaves | haste; none |
| Rift with 0, X−1, X and more cards; a token; a commander, both answers; a stolen creature; a planeswalker; the target gone | rule 9, each; no roll |
| Yojimbo over four turns, the counters and chapters; entered in combat | I to IV, one a turn; sacrificed once IV has resolved, not before |
| IV on the stack and Yojimbo dies; IV countered; proliferate at 1 and at 3 lore | still Treasures; sacrificed; II; IV, then sacrificed |
| Yojimbo stolen; all abilities lost; a token copy (Helm of the Host) | rule 14; rule 13; starts at I |
| The tax: Yojimbo gone, a creature that enters later, your planeswalker, Ghostly Prison beside it, a goaded creature, your next turn, you leave | rule 16, each; no exception |
| IV with three opponents: two 4-power creatures of one, one of another | X = 2 |

**Ablations,** each failing by name: an ignored die counts; abilities of a higher level already there; the card goes on top; the Saga sacrificed while its chapter waits; the tax ends with Yojimbo.
**Random games** (counted, never 0 over the 1,000): a level gained, a die ignored, a card put under X, each chapter, an attack taxed by a chapter, a Saga sacrificed. New cards must not take the only seed that covers an older case.

## No card lost, no slowdown
- All supported cards against 0.3.74, verdicts and texts, stamped as delivered and with the new version. The four of 0.3.74 too.
- 25 games without these cards: the same logs. **Speed:** no slower than 0.3.74. Time is unsteady on these machines; **memory allocated is exact** and shows a new list or walk at once: compare `GC.GetTotalAllocatedBytes` for the same games on both builds (review of PR 51). No new walk over the battlefield: rules 10 and 12 look only when the database has a Saga, rule 1 only when it has such a static.

## Code map entries
`effect rollDice`, `trigger rollsDice`, `static attackCost`, `effect enterWithCounters`, `trigger firstMainPhase`, `effect moveZone`, `effect createToken`, `cost sacrifice`, `static attackLimit`. By name: `RollDiceNow`, `DiceResultOf`, `RollWithMana`, `EffectiveTriggers`, `StaticConditionHolds`, `GoToStep`, `RunSbaOnce`, `AttackCostOf`, `Goad.EndingMarks`, `NamedCounters`, `AbilityShapes`, `ObjectMovedZoneEvent`. `DefaultUnimplementedSubtypes` refuses `Class` and `Saga` today. New code: `EngineClassLevels.cs`, `EngineSagas.cs`. `docs/INVARIANTS.md`: whole; most at stake I3, I4, I6, I7, I8.

## Records
The open DSL version (STATUS says which). DECISIONS, engine and PlayerApi: the next free numbers. New open items: level bars with other costs, read ahead, removing lore counters, Sagas that turn into something, "reroll" and dice modifiers (706.2).

## For the Builder project
- **Compiler:** three cards, forms in `COMPILER_README.md` when merged.
- **Play:** nothing breaks. A bot gains levels and uses the Rift only with a role in its profile; the page needs the level and the tax shown.

## Readings for the user
None. Every case has a rule number or a Wizards ruling.

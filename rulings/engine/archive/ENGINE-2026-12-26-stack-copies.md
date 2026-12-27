# Engine ruling: copies and new targets on the stack (Strionic Resonator, Wyll's Reversal), then Chaos Dragon

Date: 2026-12-26 · **Builder model: Opus. Reviewer model: Opus** (copy, pause/resume, a changed question, the DSL schema). **This page is also the walkthrough:** no second one and no stop before code. Written against PR 55's head `e031f68` (0.3.78). Where the code contradicts it, stop and say so.
Advances: ROADMAP milestone 3, slice 10 of `notes/engine-order.md`. Tests, random games, process and report: `notes/engine-slice-checklist.md`.

**In plain terms:** three cards. Strionic Resonator (Frodo) makes one of your triggered abilities happen twice. Wyll's Reversal (Vrondiss) points a spell or ability at something else, and with a good roll copies it too. Chaos Dragon (Vrondiss) must attack, but not the players who rolled highest. What could go wrong: a copy obeys the wrong player, a spell gets an illegal new target, or something that is now targeted doesn't notice.

**One build session, a full one,** with the drop order below. **General** (Commander-legal cards, text search): 15 copy a target ability, 34 choose new targets for or change the target of something on the stack, 124 attack each combat or turn if able, 7 add to a roll of a die. Only Chaos Dragon says "each player rolls".

## Order of work
| # | What | CR |
|---|---|---|
| 0 | One test left over from the review of PR 55, see Design | |
| 1 | Copy a triggered ability on the stack, with new targets; **Strionic Resonator** whole | 707.10, 113.7a |
| 2 | Choose new targets for a spell or ability on the stack; what is newly targeted notices (closes O-44) | 115.7d to 115.7f, 603.2e |
| 3 | Copy any spell or ability that has targets: activated abilities, and Aura spells, whose copy becomes a token | 707.10, 608.3f |
| 4 | A number added to a roll, table rows above the die; **Wyll's Reversal** whole | 706.2, 706.3a |
| 5 | Attacks each combat if able; every player rolls; can't attack certain players this combat; **Chaos Dragon** whole | 508.1c, 508.1d, 706.4 |

**Drop first: row 5 whole** (then its own slice after 12). **Then rows 3 and 4 together:** Wyll's stays refused by name until both work, Aura spells included, because it may target one. Rows 0 to 2 never drop. Not here: "change the target" (115.7a to c), a copy of a creature spell (neither card can make one: a creature spell has no targets, and Strionic takes only triggered abilities).

## Magic rules (exact)
**The copy (rows 1 and 3)**
1. A copy of an ability is put on the stack above the original and resolves first. It isn't cast or activated and didn't trigger: nothing that watches those sees it, and "triggers an additional time" doesn't apply (707.10; Wizards 2020-09-25, Lithoform Engine).
2. Controlled by whoever made the copy. "You" in it is that player (707.10). Its **source is the original's source**, also when that has left the battlefield (707.10b, 113.7a).
3. Copied: modes, X, the number of targets, a division, which costs were paid, and what the trigger saw ("that creature", "that player", "that much"). Not copied: choices made on resolution. "You may", a payment and a search are asked for each separately (707.10; Wizards 2018-03-16).
4. An intervening "if" is checked again as the copy resolves, for the copy's controller (603.4).
5. A linked ability stays linked: "exile until this leaves" copied exiles two cards, and both return when the source leaves (Wizards 2018-03-16, Fiend Hunter). If the source is gone as the copy resolves, nothing is exiled (610.3).
6. A delayed trigger that is on the stack is a triggered ability too, and so are ward and the monarch's triggers. If a trigger creates a delayed one, its copy creates another.
7. Strionic targets a triggered ability **you control**, whoever controls the source. With or without targets. Gone or not yours on resolution: nothing happens (608.2b). It can't target activated abilities or spells; it is itself activated.

**New targets (rows 1 to 4)**
8. For a change: any number of the targets may stay, even illegal ones. Each **new** one must be legal, and must not make an unchanged one illegal. Only the final set counts (115.7d, 115.7e). For a copy the same (707.10c). So with one illegal and one legal target, the player may change just one of them. The engine's copy question can't do that today: it wants all or none.
9. The number of targets, the modes, X and a division never change (700.2f, 115.7f; Wizards 2020-04-17, Deflecting Swat). The same thing can't be chosen twice for one word "target" (115.3).
10. Legal **for whom:** new targets of the original are judged for the original's controller and source (hexproof, "you control", "an opponent"), though Wyll's controller picks them. Those of the copy are judged for the copy's controller. A spell or ability can't target itself (115.5). For a counterspell, Wyll's Reversal itself is a legal new target: it is still on the stack while it resolves (608.2n).
11. A permanent that is **newly** targeted becomes the target of that spell or ability, controlled by its own controller: ward and "becomes the target" trigger. One that already was its target doesn't trigger again (603.2e, 702.21a). For a copy, all its targets become targets (as today, D94).

**An Aura spell copied (row 3)**
12. The copy resolves as an Aura spell does: attached to its target (608.3c), but as a **token** that isn't "created" (608.3f): token doublers and "whenever you create a token" do nothing; "enters" triggers do. Illegal target: it doesn't resolve and ceases to exist (608.3b, 707.10a).

**Wyll's Reversal (row 4)**
13. It targets a spell or ability that has at least one target. What counts is what was chosen when it went on the stack; targets that became illegal since still count (115.9a). Mana abilities are never on the stack.
14. The result is the die plus the greatest power among creatures **you control** as the ability resolves; no creatures: 0 (107.2). A negative power is used as it is (107.1b). "The result" everywhere is after the addition; the Puzzlebox gives that many counters (Wizards 2022-06-10). Ignored dice are ignored before anything is added.
15. 15 or more: new targets for the original first, then the copy, which starts from the **changed** targets, then new targets for the copy. A result below 1 fits no row: nothing happens (706.3a).
16. All of it happens while Wyll's resolves. No one responds between the roll and the choices.

**Chaos Dragon (row 5)**
17. "Attacks each combat if able" is a requirement (508.1d). It counts beside goad: a goaded Dragon has more requirements, and the declaration must obey as many as possible. No player has to pay to attack. Tapped, or nobody it can attack: it stays home.
18. The trigger: at the beginning of combat on your turn, each combat. Every player still in the game rolls one d20, in turn order from the active player (101.4), and each roll is that player's own: their extra dice, their "whenever you roll" triggers.
19. The highest result is found over all players, you too. If you alone rolled highest: no restriction (Wizards 2021-07-23). Every opponent who has the highest result is barred, with a tie for the top all of them.
20. The Dragon can't attack those players, nor a planeswalker controlled by one of them as attackers are declared. A restriction beats a requirement (508.1c, 508.1d). If all opponents are barred it can't attack. It ends with this combat, and holds for this Dragon only: if it left and came back it is a new object (400.7).

## Design
- **Row 0.** The memo answers only for the state's own object. The review removed that check (`ReferenceEquals`, `LayerReadMemo.cs`) and `LayerReadMemo`, `LayerTests`, `Copy` and `PreviewTests` all still passed. Add a test that asks for the characteristics of a changed copy of an object (`o with { ... }`) after the original was read, and show it failing without the check. If no caller can ever do that, say so in the report instead.
- **One path for copies.** `copySpell` is a spell's only effect today (`Engine.cs`, `CardEffect.CopySpell`; `CommitStagedCopy` ends by moving the **resolving spell** to the graveyard). Make it an effect that can stand in an effect list of a spell or an ability, with the usual tail. Twincast and its logs stay as they are.
- **A copied ability** needs an event of its own: it puts a complete stack item on the stack, a copy of the original's (`StackItem`, `Objects.cs`) with a new stack id, the new controller and the chosen targets. `TriggerPlacedEvent` can't serve: its fold takes the trigger from the queue. The item is stated in full in the event (I3, I4). Check every field that names a player: per-player targets sit in `Pump.TargetPlayers`, and must change with the targets.
- **Changed targets** need an event too: stack id and the new list. Both events call `DetectTargetTriggers`: the copy with all its targets, the change with only those not targeted before, and the original's controller as `byPlayer`.
- **The question.** Extend `ChooseCopyTargetsRequest` rather than add a second one: which item, whether it is a copy or a change, for each target the present one, and the legal new ones. The answer is empty (keep all, as now) or the full list, place by place: a place that repeats the present target is accepted unchecked, every other is checked, then the whole set (rule 8). An answer that is legal today stays legal. Modes and separate groups ("target" said twice) are asked one after the other as `AskModalCopyTargets` does; nothing is committed until the last. No option but the present ones: not asked.
- **Legal targets** come from the functions that are used at cast, activation and placement (`ValidateTarget`, `TriggerTargetOptions`, `AbilityAsSpell`), called with the item's controller and source, not the chooser. No second copy of the rules.
- **Leaving:** if the chooser leaves, the targets are kept; if the item goes (its controller left), the rest is skipped (800.4a; `Engine.cs` near 1510 does it for copies).
- **Targeting something on the stack:** `TargetType.StackItem` exists for spells. The target word needs: spell, activated or triggered ability; controller; "with one or more targets". Hidden information: the option text names only what is public.
- **An Aura copy** goes to the battlefield as a token on the path of a resolving Aura, **not** through token creation (I19 stays true: say so in its entry).
- **The roll.** `rollDice` gets an amount to add, read as it rolls. `DiceRolledEvent` keeps the natural numbers, the addition and the result, and older logs keep their bytes. Rows may then go beyond the die, and the last may be open ("15+"). Row effects may refer to the spell's own target; they still can't choose one of their own.
- **Attack rules.** `MustAttack`, `RequirementsObeyed` and `CheckAttackRequirements` (`EngineGoad.cs`) read only `GoadedBy`; add the static there, and give the messages words that fit both. The restriction is asked in the one place that lists what a creature may attack, for players and `AttackablePlaneswalkers`, so that offers, suggestions and the check agree. `SharedPlaces` counts together: a Dragon that is barred is not one of the bound.
- **Every player rolls:** one ability, one roll after another, each a `DiceRolledEvent`; then the results are compared. Stored for this combat like other "this combat" effects, on the object's id.
- **Player API** (minor, additive): the changed question; the restriction shows in `AttackerOption` as fewer places.

## Cases to test, beyond the checklist
| Case | Expected |
|---|---|
| Strionic on a trigger without targets, with one, with "up to one" and none chosen, with a target per opponent, with modes, with "you may pay", with "that much" (not 1) | rules 1 to 3, each |
| The source left; the trigger's "if" is no longer true for the copy; a delayed trigger; a ward trigger; the monarch's draw | rules 2, 4, 6 |
| "Exile until" copied, then the source leaves; the source gone first | rule 5 |
| The original is countered in response to Strionic | nothing happens |
| Two targets, one illegal: change only the other; change both; swap the two; the same one twice; answer empty | rule 8, 9 |
| Wyll's on an opponent's removal spell: your hexproof creature, theirs | rule 10: not yours, theirs yes |
| Wyll's on an opponent's trigger, then the copy: "you" and "an opponent" in it | rule 2, 10 |
| Wyll's on a counterspell, pointed at Wyll's | allowed; the counterspell then does nothing |
| New target with ward, whose controller is or isn't an opponent of the **original's** controller; a target kept that has ward | rule 11, each |
| An Aura spell copied: with a token doubler and an "enters" trigger; the target dies in response | rule 12 |
| Rolls: natural 10 with power 4 and 5; 20 with 6; no creatures; power -1 and a 1; with Barbarian Class; with the Puzzlebox | rule 14, 15 |
| Dragon: every tie; you alone highest; all opponents tied; a goaded Dragon; an attack tax; a planeswalker that changes sides after the roll; two combats in a turn; two Dragons; a player who left | rules 17 to 20, each |
| A player leaves during each question; a preview at each | 800.4a, I24 |

**Ablations,** each failing by name: the copy keeps the original's controller; the copy is counted as a trigger; new targets judged for the chooser; the change isn't noticed by ward; an unchanged target triggers again; the token Aura is doubled; the addition is left out of the result; the restriction ignores planeswalkers.
**Random games** (counted, never 0 over the 1,000): a triggered ability copied; targets changed; a spell copied by Wyll's; a Dragon kept from a player. New cards must not take the only seed that covers an older case.

## No card lost, no slowdown
- All supported cards against 0.3.78, verdicts and texts, stamped as delivered and with the new version; the shape cards too. Check **after the last change of code**.
- 25 games without these cards: the same logs, and memory allocated no more than 0.5% above 0.3.78.

## Code map entries
`effect copySpell`, `effect rollDice`, `trigger beginningOfCombat`, `static attackLimit`, `effect counter`. By name: `CommitStagedCopy`, `AskModalCopyTargets`, `CopiedChoices`, `DetectTargetTriggers`, `CommitTriggerPlacement`, `TriggerTargetOptions`, `TriggerTargetLegal`, `AbilityAsSpell`, `IsAuraSpell`, `RollDiceNow`, `DiceResults`, `MustAttack`, `AttackablePlaneswalkers`, `SharedPlaces`. `docs/INVARIANTS.md`: whole; most at stake I3, I4, I7, I17, I18, I19, I24. `docs/DECISIONS.md`: D84, D94, D104, D107, D108, D115.

## Records
v0.47 shipped with 0.3.77, so new words need a new DSL version (look again just before the push). DECISIONS, engine and PlayerApi: the next free numbers. O-44 is closed. New open items: "change the target" (115.7a to c), a copy of a creature spell.

## For the Builder project
- **Compiler:** up to three cards, forms in `COMPILER_README.md` when merged.
- **Play:** the page must say whether it asks for the copy or the original; the bots may keep all targets (the empty answer), and need a rule for when Strionic is worth using. Say in the report what an unchanged bot does.

## Readings for the user
Two, from the rules' own words, without a card ruling:
1. Wyll's: if a creature was already a target and stays one, ward doesn't trigger again; if it is newly chosen, it does (603.2e).
2. Chaos Dragon: if you tie with an opponent for the highest roll, that opponent did have the highest result, so the Dragon can't attack them.

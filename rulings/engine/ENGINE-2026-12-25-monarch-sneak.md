# Engine ruling: the monarch, sneak, finality counters (Crown of Gondor, Leonardo), and what a leaving player still controls

Date: 2026-12-25 · **Builder model: Opus. Reviewer model: Opus** (casting, replacement, combat, the DSL schema). **This page is also the walkthrough:** no second one and no stop before code. Written against the merged code of 0.3.76 (PR 53). Where the code contradicts it, stop and say so.
Advances: ROADMAP milestone 3, slice 8 of `notes/engine-order.md`. Tests, random games, process and report: `notes/engine-slice-checklist.md`.

**In plain terms:** two Slow Samurai cards. Crown of Gondor brings the monarch: one player draws an extra card each turn, and loses the title to whoever hits them. Leonardo slips into an attack in place of an unblocked creature, and brings small creatures back from your graveyard once. What could go wrong: a creature arrives in combat at the wrong moment or attacks the wrong player, or a finality counter fails to exile.

**One build session, a full one,** with the drop order below. **General:** 63 legal cards name the monarch, 43 finality counters, 27 have sneak.

## Order of work
| # | What | CR |
|---|---|---|
| 0 | Two leftovers of the review of PR 53: what a leaving player controls but doesn't own is exiled; `Redact` hides a commander that is face down | 800.4a, 800.4c |
| 1 | The monarch, and **Crown of Gondor** whole | 726, 603.4 |
| 2 | Finality counters | 122.1h |
| 3 | Casting creatures from your graveyard during your turn, with such a counter | 601.3 |
| 4 | Sneak; **Leonardo, Sewer Samurai** whole | 702.190, 506.3, 508.4 |
| 5 | Myriad may attack a planeswalker | 702.116a |

**Drop first: row 5** (no deck line). **Then rows 2 to 4 together,** never one of them: Leonardo stays refused by name until all three work. Rows 0 and 1 never drop. Not here: the initiative (727), ninjutsu (702.49), sneak on anything but a creature card.

## Magic rules (exact)
**A player leaves (row 0)**
1. In this order (800.4a): their cards leave the game; effects that give them control end; what they control on the stack and isn't a card ceases to exist; then **everything still controlled by them is exiled**, at once: a permanent, or a card on the stack. It is a real move to exile: "leaves the battlefield" triggers of others see it, and a commander's owner may then put it into the command zone (903.9a).
2. "Still controlled" is the derived controller. If a third player controls the permanent through an effect, it stays; when that effect ends, it is exiled then (800.4c).

**The monarch (row 1)**
3. No monarch at first. One at most: a new one replaces the old (726.1, 726.3).
4. Two triggers with no source, controlled by whoever was the monarch **as they triggered** (726.2): at the beginning of the monarch's end step, that player draws a card; whenever a creature deals combat damage to the monarch, its controller becomes the monarch. The first still draws for the first monarch if the crown moves in response (Wizards 2023-06-16). In the second "its controller" is read as it resolves, by last known information if the creature is gone. Combat damage only, and to the player, not to their planeswalker. Two creatures: two triggers.
5. The monarch leaves the game: the active player becomes the monarch at the same time; if that is the one who leaves, or there is no active player, the next player in turn order (726.4).
6. The Crown's trigger: a legendary creature you control enters, itself any creature, tokens too. "If there is no monarch" is checked as it triggers and again as it resolves (603.4). Two at once: two triggers; the second does nothing.
7. Equip {4}: {3} less while the player who activates it is the monarch; fixed as the cost is determined (601.2f). Other reductions add up; never below {0}.

**Finality counters (row 2)**
8. Any permanent, not only a creature: if it would go to a graveyard **from the battlefield**, exile it instead. Destroyed, sacrificed (as a cost too), 0 toughness, the legend rule: all of them. To the hand or library: as usual. More than one counter changes nothing. It isn't an ability: losing all abilities doesn't help (Wizards 2026-01-27).
9. It didn't die, so nothing that says "dies" triggers. With another replacement of the same move, the affected permanent's controller picks the order (616.1). Tokens too.

**Leonardo (rows 3 and 4)**
10. During your turn you may cast creature spells with **power or toughness** 1 or less from your graveyard: 1/5 and 5/1 both. The card's own numbers, {X} as 0; a power of "*" that the engine doesn't compute outside the battlefield is not offered. All costs and all timing rules hold: main phase, empty stack, unless the card has flash (Wizards 2026-01-27). Another way to pay is allowed, sneak included, with its own timing.
11. The permission is asked for when the cast begins, not again: Leonardo may leave after that (601.3). The creature **that this spell becomes** enters with one finality counter, also when Leonardo is gone by then. A copy of the spell isn't cast, so no counter.
12. A card that both Leonardo and another effect let you cast (Norika): take the other one, which adds no counter.
13. Sneak: another cost instead of the mana cost: its mana **and** one unblocked creature you control returned to its owner's hand. Only in **your own** declare blockers step, after blocks, whenever you have priority, with a non-empty stack too. Taxes and reductions apply; it can't be combined with another alternative cost, so not with a free cast (118.9a).
14. "Unblocked": an attacking creature that nothing was declared to block, still in combat; a creature that entered attacking in that step counts (508.4d). A token may be returned; it ceases to exist. The creature needn't be yours: it goes to its owner's hand.
15. The creature enters tapped and attacking **what the returned one attacked**, the player or the planeswalker, without a choice (702.190b). If that player has left, or the planeswalker is gone or changed sides to one who isn't defending, it enters tapped and doesn't attack (508.4a). It is unblocked, and it never "attacked": no attack triggers, no attack cost, nothing for "attacked this turn" (508.4, 508.4c, 508.4d).
16. It deals damage in this combat, first strike too: Leonardo has double strike, so a first-strike damage step may exist only because he came in (510.4). The returned creature deals none.
17. Countered, or the spell left the stack: the returned creature stays in its hand; it was a cost.

**Myriad (row 5)**
18. For each token its controller chooses, as it is made: that opponent, or a planeswalker they control. Separately for each token, all before any token enters (they enter together, Wizards 2015-11-04).

## Design
- **Row 0.** `ApplyPlayerLeft` (`Events.cs`) today removes a leaver's spells from the stack and deletes the object, whoever owns it, and leaves permanents alone. Keep the fold mechanical (I4): the exile is ordinary moves (I5) logged by `LeavePlayer` straight after `PlayerLeftEvent`, before anything is asked again, and by the same path when a player loses. The card on the stack must still exist then. 800.4c: at the main loop's pass, where `AddHiddenCardLookers` sits, any permanent whose derived controller has left. Ask only when someone has left and owner differs from controller, or every pass pays for it. Tests to paste: `notes/hidden-cards-review-probes.cs.txt` (both fail today).
- **Row 1.** `Monarch` on the state, null and left out of the JSON when there is none, so older logs keep their bytes. One event sets it. The two triggers are queued by the engine, not by a card (`QueueTrigger`): the end step where other end-step triggers are found, and `WatchDamage` for a combat damage event to the monarch. They have no source object: check every reader of a trigger's source (view, ordering text, `StackDescription`, `ValidateState`). **Probed on 0.3.76:** "+1/+1 for each creature you control" and "whenever a legendary creature you control enters" pass today; there is no word for the condition or the effect. Needed: the effect `becomeMonarch` (you), the condition `noMonarch` for `interveningIf`, and a gate on an equip ability's own cost modifier. That modifier exists for ordinary activated abilities (`costModifier`, with `turn`; `AbilityTotal`, `Costs.cs`) but is refused inside `equip`: allow it there with the one gate `ifMonarch`.
- **Row 2.** `finality` is on the `ruled` list of `namedCounters` and refused everywhere. The replacement is made up for the move, like the commander's (`SynthCommanderReturn`, `CommanderReturnId`, `Effects.cs`): one for each permanent that has the counter, never stored, no matter how many counters. It must take part in the 616.1 choice like a stored one. Give it an ability index of its own in the id. Then `finality` may be placed only by row 3; elsewhere it stays refused by name until a card needs it.
- **Row 3.** A static beside `castFromTop`, `castFromGraveyard` with `spells`, a gate "during your turn" and the counter as part of its form. `GraveyardCastAllowed`, `AddGraveyardCastOffers`, `BeginCast` and `WaysToCast` already read one answer: let it say yes for the static too, read afresh, with no `PlayPermission`. `AnyCastFromGraveyard` on `CardDatabase` first, as `AnyCastFromTop`. The counter travels as `CastChoices` do, onto the permanent as an entry counter (614.12, together with other entry counters). `stats` is refused for spells today and `SpellView` has no power or toughness: add both, for printed numbers; "or" is `anyOf` with two members.
- **Row 4.** A new kind in `Ways`: `sneak`, a card field `sneak` with a mana cost. `WaysToCast` lists it only when rule 13's moment holds; `CanCastNow` must then ask by way, because the printed way is not allowed at that moment. The creature to return is chosen like the permanent that flashback taps (`TapForCost`, `TapCostOptions`, `AbilityCostChoiceRequest`): the same path with a kind `return`, and it is returned as costs are paid, with the other cost moves, once. What it attacked is noted **before** it leaves, carried in `CastChoices` to the resolving spell. Entering: `MoveZone` tapped, then `AttackerAddedEvent`, which needs a planeswalker (`AttackerDecl` has it; myriad's token needs the same). Check what decides whether there is a first-strike step after the creature came in, and that the engine offers priority in the declare blockers step whenever a sneak card could be cast.
- **Row 5.** After the yes for an opponent who controls a planeswalker, a `ChooseObjectsRequest` with their planeswalkers, 0 or 1: none is the player. No new kind of question. Asked before any token is made; a planeswalker that is gone by then: rule 15's second half.
- **Player API** (minor, additive): `PlayerView.Monarch`; the `sneak` option of `AlternativeCostRequest`; `CostKind` `return`. Finality shows as any counter.
- **Text:** as printed, "Sneak {2}{W}{W}" without a reminder.

## Cases to test, beyond the checklist
| Case | Expected |
|---|---|
| The two tests of row 0; a permanent a third player controls, then that effect ends; a token; a commander | rule 1 and 2, each |
| A player loses by combat damage with stolen cards on the battlefield and on the stack | exiled, no exception, replay equal |
| No monarch; a legendary creature enters; two at once; a monarch appears in response | rule 6, each |
| The monarch is hit by two creatures of one player, by a double striker, by a planeswalker's damage, by noncombat damage; their planeswalker is hit | rule 4, each |
| The crown moves with the draw trigger on the stack | the first monarch draws |
| The monarch leaves on their own turn; on another's; as the last hit kills them | rule 5; the dead player's attacker is the active player here |
| Equip as the monarch, not as the monarch, with another reduction | {1}; {4}; never below {0} |
| A finality counter: destroyed, sacrificed as a cost, 0 toughness, bounced, two counters, abilities lost; beside "if it would go to a graveyard, exile it" | rule 8 and 9; both orders |
| The graveyard: 1/5, 5/1, 2/2, a noncreature, another player's turn, no Leonardo, Leonardo gone in response | rule 10 and 11, each |
| Sneak: no attacker, only blocked ones, an unblocked one, a token, a stolen one; on the opponent's turn; in another step; with the stack not empty | rule 13 and 14, each |
| The returned creature attacked a planeswalker; that player or planeswalker is gone on resolution; the spell is countered | rule 15 and 17, each |
| Leonardo by sneak when nobody else has first strike | he deals damage twice |
| Sneak from the graveyard through another Leonardo | allowed, tapped, attacking, with a counter |
| The cast is taken back at each question | nothing returned, the same offers |

**Ablations,** each failing by name: the leaver's stolen permanent stays; the monarch isn't replaced; the second check of "no monarch" is left out; finality ignored on a sacrifice; a sneaked creature chooses freely what it attacks; sneak allowed for a blocked creature.
**Random games** (counted, never 0 over the 1,000): a monarch made, moved by damage, drawn for; exiled by finality; cast from the graveyard; sneaked in; a permanent exiled because its controller left. New cards must not take the only seed that covers an older case.

## No card lost, no slowdown
- All supported cards against 0.3.76, verdicts and texts, stamped as delivered and with the new version; the shape cards too. **Check after the last change of code,** not before it.
- 25 games without these cards: the same logs, unless a player left with a stolen card (say which), and memory allocated no more than 0.5% above 0.3.76 (`GC.GetTotalAllocatedBytes`).

## Code map entries
`keyword myriad`, `keyword equip`, `effect castFromGraveyard`, `static castAsThoughFlash`, `replaces entersBattlefield`. By name: `ApplyPlayerLeft`, `LeavePlayer`, `AddHiddenCardLookers`, `Redact`, `WatchDamage`, `AbilityTotal`, `SynthCommanderReturn`, `SelfEntries`, `NamedCounters`, `GraveyardCastAllowed`, `WaysToCast`, `WhyNotWay`, `CanCastNow`, `TapCostOptions`, `AttackerAddedEvent`, `FinishMyriad`, `AskMyriad`, `DealsThisStep`. `docs/INVARIANTS.md`: whole; most at stake I4, I5, I6, I11, I18, I23. `docs/DECISIONS.md`: D78 (myriad), D101 (ways to pay), D107 (planeswalkers), D110.

## Records
The open DSL version (STATUS says which; look again just before the push). DECISIONS, engine and PlayerApi: the next free numbers. New open items: the initiative, sneak on noncreature cards, finality placed by other effects.

## For the Builder project
- **Compiler:** two cards, forms in `COMPILER_README.md` when merged.
- **Play:** the page shows who is the monarch; the bots need a rule for sneak. Say in the report what an unchanged bot does.

## Readings for the user
None. Every case has a rule number or a Wizards ruling.

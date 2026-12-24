# Walkthrough: convoke, and mana that triggers when spent

**Design only**, written with ruling `ENGINE-2026-12-24-convoke.md`; it stands in for the builder's walkthrough. Code read at engine `943064d` (0.3.58); no convoke code was tried. Checked and corrected 2026-12-24 by a second Opus session. Ward, modes and {X} have changed some of this code since: §0 says where; elsewhere follow their shape, keep the rules here. Where the code contradicts this page, stop and say so.

## 0. What ward, modes and {X} left (0.3.62; added 2026-12-24 by the {X} reviewer, read in the code)
- **Questions before the payment** all come from `ContinueCastChoices` (`EngineCastChoices.cs`): modes, way to pay, gift, X, then targets. X is `PendingCast.X`; `TotalCastCost` reads it by itself. `LockedCost` never has an {X} left in it (`CanPay` throws on one), so "what is left" of it doesn't either.
- **The greatest X** (`CastXRequest`, `EngineXCosts.cs`) asks only `CastAffordable`, by doubling and halving. Once that counts creatures, X follows; it relies on "if X can be paid, every smaller X can too", which creatures keep. The offer prices the spell at X = 0.
- **What was chosen** rides on `CastPayTail.Choices` and `CastTail.Choices`; the creatures get a field of their own on `CastPayTail`, as §4 says, since a copy must not take them along.
- **A leave** while modes, gift, X or a mode's targets are asked goes through `RecheckChoicesAfterLeave`, which asks again and so counts the creatures afresh. `RecheckPaymentAfterLeave` covers only §1's steps 3 and 4 and still uses `AffordableWithSources` (§3).
- **Ward built no check before the commit of a cast.** For payments on resolution, `RunResolutionPay` treats "can't pay any more after a leave" as declined. A cast still throws there: the check of §5's last row is yours.
- **Restricted mana** (§6, first cause) now also makes the greatest X too high: see step 1 of the ruling.

## 1. Order of events
| Step | What happens | CR |
|---|---|---|
| 1 | Modes, way to pay, gift, X, targets: unchanged | 601.2b-c |
| 2 | The total is locked in | 601.2f |
| 3 | **One question:** which mana sources, and which creatures | 601.2g, 702.51a |
| 4 | How the rest is paid from the pool, as today, on **what is left** of the total | 601.2h |
| 5 | Commit: sources, then the creatures are tapped, then discard, life and mana as today | 601.2g before 601.2h |
| 6 | The card moves to the stack; it is cast; triggers wait for the next priority | 601.2i, 603.3 |

One question, not two: the player weighs lands against creatures. The rules' order shows in the events of step 5.

## 2. The question
Extend `ManaSourcesRequest`; no new request type.
- `Convoke`: a list of (creature, pays), one entry for each way: each of its colours that the total still asks for, and generic if the total has any. Omitted when empty, so every other payment serialises as before.
- `SuggestedConvoke`: indices, beside `Suggested`. The two together always pay.
- The answer gets `Convoke`: indices. Leaving it out means none.
- **Asked when** the spell has convoke, the total isn't {0} and the list isn't empty, also if the pool already pays. Today `RequestManaPayment` asks only when the pool is short. Then the suggestion is empty.

**Suggested:** mana first, creatures only for what mana can't pay, as few as possible. Among creatures: those without a mana ability first, then lowest power, then id. Same input, same answer (P3 of Play depends on it).

**Checking the answer** (I15: a refusal logs nothing, the question stays):
1. The options are worked out again from live state and must match, as today.
2. No object twice, over both lists.
3. Each creature takes away one symbol. A coloured pick takes a plain symbol of that colour, else a hybrid or Phyrexian symbol with that colour. A generic pick takes {1}, or one of the two of a {2/W}. Where several hybrid symbols fit, accept if some way pays, and take the first such way in the cost's printed order, so that what is left is always the same (I8). Nothing left to take: refused.
4. What is left must be payable from the pool plus the chosen sources, counting the restricted mana this spell may use and the tagged mana already in the pool (step 1 of the ruling).

What is left becomes the cost shown by `ManaPaymentRequest`; the locked total stays on the staged cast. Phyrexian symbols a creature paid cost no life.

## 3. Affordability: one rule, not two
`CastAffordable`, `Feasible` and `PlanFor` already decide by matching units to symbols. A creature is one more unit.
- **An object is one unit.** A creature with a mana ability is one source with several uses, never a source and a convoker. `PlanSources` groups by object already: add the convoke uses there, for a convoke spell only. `PriceActions` works out one source list for all offers and doesn't go through `CastAffordable`: a convoke spell needs its own list there, or the offer and the cast disagree.
- **Trap: a colourless creature is not {C}.** `ManaPool` has no "generic only" mana. Give it a unit with an empty colour mask: `PaysWithUnits` then counts it for the total and for no colour. A creature never gets the {C} bit. Test with a made-up convoke spell that costs {2}{C}.
- **Trap: sources that make more than one mana** go through `Plus(pool, …)`, which needs real mana. For convoke uses, lower the cost there instead of raising the pool.
- **Trap: no excess.** Mana may be left over, creatures may not. `PlanFor` drops needless sources from the end of its order, so creatures come last in it.
- `Payable` stays "the pool alone pays". `Affordable` counts creatures. `ManaPlan` holds only its mana steps, since tapping a creature for convoke isn't an action a player can take on its own; the question covers the rest. Say so in `PLAYER_API.md`.
- `SpellChoice` (which ways to pay are possible) and {X}'s greatest X go through `CastAffordable`, so they follow by themselves. Check that no caller still uses `AffordableWithSources` for a spell: `RecheckPaymentAfterLeave` does today, and it also leaves out restricted mana.
- Activations, ward, attack costs and payments on resolution never see convoke.

## 4. Commit
The creatures ride on `CastPayTail` as a list of ids, like `DiscardIds`. `RunCastPay` taps them with `ObjectTappedEvent`, then goes on. Tapping can't be replaced or pause. The cost in the tail is what is left.
- **Log (I8):** the answer is logged as every answer is; the taps are facts. `SpellCastEvent` needs no new field while "creatures that convoked it" is refused.
- **Legal before, legal now:** nobody acts between question and commit, but the chosen sources are used first, and that alone can change a creature: a sacrificed source may have been what made an artifact a creature, gave you control of it or gave it its colour. 702.51a looks at the creature when it is tapped, after the mana abilities (601.2g-h). So the check of §5's last row always runs just before the taps, not only after a leave.
- **Tapped once:** `RunCastPay` starts again after each discard and after the life payment. Empty the list on the tail once the creatures are tapped, as `DiscardIds` does.
- **Becomes-tapped triggers** come from `ObjectTappedEvent` as they do for attackers. Their mana or Treasures come after the cast.

## 5. A player leaves (800.4a)
| When | Result |
|---|---|
| While step 3 or 4 is asked | ask again from live state if a source **or a staged creature** changed; nothing pays any more: the cast is reversed (734.1), as today |
| The caster leaves | the cast is dropped |
| After the last answer, while a sacrificed source waits for a 616.1 choice, someone leaves and takes a staged creature | today's code would throw at the payment. Check just before tapping: every creature is still there, untapped, yours, a creature, and of the colour it pays for, and the pool pays what is left. If not, the cast is reversed: nothing tapped, the card stays where it was, the mana made stays in the pool |

The last row is a declared approximation: 734.1 would also let the player take back the mana abilities. Ward's walkthrough §5 found the same gap for payments on resolution; what it built is in §0.

## 6. Tags on mana made while paying (step 1 of the ruling)
- `CommitSources` adds mana with `ManaAddedEvent` and no pile, in two places: the plain path and `RunStagedSourcesTail`. Both must pass `PileFor(…)`, as the ordinary activation does. `StagedSourcesTail.Adds` has to carry it.
- `Plus(a, b)` returns a pool without `a`'s piles. `CheckSourcesAnswer` and `Projected` build on it, so mana already tagged in the pool vanishes once one source is chosen (played: the suggested answer is refused). Keep `a`'s piles there. `Feasible` and `PlanFor` flatten first and are right as they are.
- `Projected`, which shows the pool after the chosen sources, must also carry the piles of those sources, or `PaymentGuardForTest` fails and a payment that names piles points at the wrong one.
- `SourcesRequest` and `CheckSourcesAnswer` take the spell and flatten the pool with `SpendLegal`, as `CastAffordable` does. For an ability, nothing changes.
- Restricted sources stay out of the plan, as declared in D72: the player makes that mana first.
- An old log without tags replays as before: the tag is part of the event.

## 7. Path of Ancestry: mana that triggers
- The rider in the DSL: `spentOn` as today, then either `grantKeyword` with `duration`, or `effects`. The loader refuses both at once, and any effect in it that needs a target or refers to the event.
- `addManaIdentity` takes `rider`. In the engine it is already an `AddMana` effect (`FromCommanderIdentity`), so `ManaTagEffect` finds it; but with a commander of **one** colour `EngineActivated.cs` adds the mana without calling `PileFor`. With several colours it goes through the colour question, which does. Test both.
- **A pile knows only the definition that made it, not the object,** and two Paths share one pile. The trigger needs its source (603.7e): add the object's id to a pile whose rider has effects, omitted when absent so that other logs keep their bytes, and don't merge piles with different ids.
- **When it triggers:** in `RunCastPay`, from the piles the payment really spent. `RidersFor` gives a **set** of keywords; triggers need a **count**: one for each mana spent (106.6a, ruling 2020-11-10).
- **How:** as a queued trigger (I7), marked as delayed so that `extraTrigger` leaves it alone (603.2d), with Path as its source, also when Path is gone (603.7e), controlled by the player who made the mana. No entry in the list of delayed triggers is needed: nothing can happen between spending and triggering that would show the difference.
- Queue it only when the spell is really cast. A replacement can stop the card on its way to the stack: carry the triggers on `CastTail` beside `ManaRiders` and queue them after `SpellCastEvent`. That is also when the ruling checks the types.
- **"Shares a creature type with your commander":** the spell's creature types against those of each of the caster's commanders. `CommanderIdentity` finds only their definitions; find the **object** by `CommanderKey` and owner, in whatever zone and under whoever's control it is. On the battlefield: `DerivedTypes`. Elsewhere: printed (903.3e asks for the current ones; nothing in the engine changes them there yet). The commander on the stack as this very spell: it shares with itself. Creature types only (205.3m), so "Equipment" never matches. No creature type: never.
- A copy of the spell spent no mana and triggers nothing.

## 8. "Other tapped creatures you control" (row 2)
Tapped is a status (110.5), not a characteristic, so no layer reads or changes it, and a static may read it live. `CharView` in the static's match needs the status; the other uses of that view pass it too or leave it unset. Let only `tapped` and `untapped` through at `staticAffected`. The layer memo is kept per state, so a tap already gives a fresh one; check that nothing added since keeps keywords longer. The selector parser accepts `state` only for attacking and blocking (`combatState`, Selectors.cs): widen it there too, or `Matches` throws.

## 9. Banner of Kinship (row 4, if room)
`enterWithCounters` takes only +1/+1 counters and a fixed number (`EntryCounterKinds`, `EntryAmountKinds`). New: a named kind, and `count` as amount. Two own entries then apply to one move: the choice, then the counters. The count binds the type chosen in the same entry (`BindChosen` with the staged answer, not the source object, which isn't there yet) and reads the state **before** the move, as `UnlessHolds` does. Always choose first, whatever order the card file lists. The other order would only give zero counters.
A token copy isn't asked for its choice (O-47): no type, no counters. Leave it so.

## 10. Preview (I24)
A cast in a preview answers the question with the suggestion, creatures included, and names them in `Choices`. They are tapped in the preview, so the combat shown after it has fewer blockers. Path's scry is hidden information: nothing is looked at, flagged as every scry is.

## 11. Tests to add to the ruling's cases
| Case | Expected |
|---|---|
| Ablations: colourless creature counted as {C}; a creature both source and convoker; tag lost in `CommitSources` | each fails, named |
| Obelisk with six creatures and no land | six tapped, no mana event; with seven creatures, seven picks are refused |
| Rescuer with two white and three green creatures; with one white and four green | works; the second is refused without a source of {W} |
| Rescuer, a white creature picked as generic and {W}{W} left without mana | refused, question stays |
| A creature that is white and green, {W} left | its owner chooses {1} or {W} |
| Creature with "{T}: add {G}": as source, then again as convoker | refused |
| Treasure sacrificed for mana with a 616.1 choice, plus three creatures | pause, then the same three are tapped; replay equal |
| The same, and the owner of a borrowed creature leaves during the pause | cast reversed, mana in the pool, nothing tapped |
| Convoke commander, second cast | the {2} tax may be paid with creatures |
| Free or {0} total | no question |
| Fíli and Kíli's mana, one Plains and one creature for a made-up convoke Dwarf | all three used |
| Carnelian Orb's {R} already in the pool, two Plains tapped while paying for a Dragon | the suggestion is accepted, the Dragon has haste |
| An artifact that is a creature only through a mana source sacrificed in the same payment, picked to convoke (made-up cards; if no such effect can be written yet, test the check on a prepared state) | cast reversed, nothing tapped |
| Convoke spell with a discard cost, two creatures | each tapped once, one event each |
| Path with a commander of one colour | the scry happens |
| Path, and an effect that makes triggers happen twice | one scry |
| Attacking creature convokes the Rescuer in the declare blockers step | still attacks, tapped, now hexproof |
| Vigilance attacker, untapped | no hexproof until tapped |
| Path's mana made while paying, and made beforehand | one scry in both cases |
| Two mana from Path across two untaps in one spell (untap effect) | two triggers, two separate scries |
| Path's mana and a commander whose type changed on the battlefield | the current types decide |
| Banner: two Samurai in play, a third enters with it | two counters |

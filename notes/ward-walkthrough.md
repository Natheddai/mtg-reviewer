# Walkthrough: ward as a triggered ability (702.21a), and "unless that player pays"

**Design only**, written by the reviewer with ruling `ENGINE-2026-12-24-ward-trigger.md`; it stands in for the builder's walkthrough. Code read at engine `943064d` (0.3.58). CR: `docs/cr/MagicCompRules_20261106.txt`. Where the code contradicts this page, stop and say so.

## 1. Order of events
| Step | What happens | CR |
|---|---|---|
| 1 | Targets are chosen. Ward plays no part: not in what is offered, not in the cost | 115.1, 601.2c, 601.2f, 603.3d |
| 2 | The spell is cast, the ability activated, or the trigger put on the stack. Now the permanent becomes a target, and each instance of ward triggers | 601.2i, 602.2b, 603.2c |
| 3 | Next time a player would get priority, ward goes on the stack above it. Several: their controller orders them | 603.3, 603.3b |
| 4 | Players may respond | 117.3c |
| 5 | Ward resolves: the targeting player pays or not. They may use mana abilities first | 118.12a, 608.2g, 605.3a |
| 6 | Not paid: that spell or ability is countered. Its costs stay paid | 701.6a-b |

Step 3 needs no new code. A trigger placed by `PlaceInOrder` queues ward, and the next `StepTriggers` pass places it, as Thunderbreak Regent's trigger is today.

## 2. What triggers, and what is stamped
- **Where:** `DetectTargetTriggers`, beside the printed `becomesTarget` triggers. Once per permanent per spell or ability, however often it is targeted (Goldspan ruling 2021-02-05), and only when the targeting player isn't the permanent's derived controller (I23).
- **Instances:** each is its own trigger. A new reader next to `EffectiveKeywords` returns a **list**: the printed ward, then one cost per surviving layer-6 grant, by timestamp. `EffectiveKeywords` can't supply it: it is a set, so two grants of `ward:{2}` become one. Played for this page: a creature with two ward {2} Equipment is charged {2} in all. "Loses all abilities" removes printed and earlier granted wards as now.
- **Queue:** through `QueueTrigger`, source = the permanent, controller = its controller. Extra triggers (Bifur) then come from `QueueExtra`; the multiplication in `WardPayment` goes.
- **Stamped on the queued trigger (I7):** the cost, the payer, and the **stack id** of the spell or ability. The three events carry it as `sc.StackId`, `ae.Item.StackId`, `tp.StackId`; `DetectTargetTriggers` doesn't receive it today. Never look the item up again by its source: one source can have two abilities on the stack.
- Nothing about the permanent is read again. Ward resolves even if it lost ward, changed controller or left (113.7a; Bronze Guardian ruling 2021-04-16).
- **Copies:** a permanent becomes the target of a copy too, with kept or new targets (Dormant Gomazoa 2010-06-15, Blue Ribbon 2022-10-07). Call the detection for `SpellCopiedEvent` with `CopyStackId`. This serves every `becomesTarget` trigger and closes that half of O-44. A copy still isn't cast (707.10).

## 3. The payment: one runner for "[effect] unless that player pays [cost]"
Ward: effect = counter the stamped stack item. Esper Sentinel: effect = you draw a card.
1. **Ward only:** the stamped item is no longer on the stack. Nothing is asked, the ability resolves.
2. The cost is worked out once, now (608.2h). Below zero counts as {0}.
3. The payer has left the game, or can't pay from pool and sources: not paid (800.4f, 118.3). No question.
4. Otherwise ask the **payer** yes or no, also at {0} (Sentinel ruling 2021-06-18: they may decline).
5. Yes: E8b's steps (sources, then allocation), nothing committed before the last answer. Commit: sources, `ManaPoolSetEvent`; the effect doesn't happen.
6. No, or no way left to pay: the effect happens.

**E8b's payment assumes that the ability's controller pays.** Change it in:
- `OptionalPossible` (`PayMana`: `run.Controller`)
- `RunResolutionPay` (`t.Run.Controller`); `ResolutionPayTail` carries no player
- `DeclinePayment`, which sets "declined" and skips; here a decline **runs** the effect
- `RecheckResolutionPayAfterLeave`, and the first line of `RecheckEffectChoiceAfterLeave`: there the asked player's leaving just runs the tail, so Sentinel would draw nothing
- `PaymentGuardForTest` and the two `Submit...` handlers, which expect `CardEffect.PayMana`

**Don't ask through `AskOptional` with `Run == null`.** On "yes" it calls `ResolveTop()` again, which is safe only while the asked player controls the ability. Stage the run in `_effectChoice` with `Player` = the payer.

**Request:** `OptionalEffectRequest` with a new optional `Cost`, omitted when null, so a bot knows it is asked to pay. The text names the spell and what happens otherwise. Then `ManaSourcesRequest` and `AbilityManaPaymentRequest` with `SourceStackId`, as today. Only the payer is asked (`PendingFor`).

## 4. Countering
- **A spell:** `MoveSpellToGraveyardOrCeasePausable(..., "countered")`, then the ward item leaves with `SpellOutcome.Counter` and `TargetStackId`. The move may pause on a replacement (616.1); the rest rides the tail, as Counterspell's does. A countered Adventure goes to the graveyard, not to exile. A copy ceases to exist (707.10a).
- **An activated or triggered ability:** no move. The same `SpellResolvedEvent` takes both items off the stack (`ApplyResolved` already removes `TargetStackId` whatever its kind). This is the engine's first countered ability: check replay, and that nothing of it happens.
- Ward's items are found by stack id, never as "the top": the countered item lies below.
- "Can't be countered" isn't in the engine. When it comes, this is the one place that must read it; the player may still pay (Lithomantic Barrage ruling 2023-04-14).

## 5. A player leaves while the question is open (800.4a)
| Who leaves | Result |
|---|---|
| The payer | Not paid (800.4f). Ward: their spell or ability left too, nothing to counter. Sentinel: you draw |
| The ability's controller | The ability left the stack: drop the question, commit nothing, no effect. The spell stays and resolves normally |
| Someone else | Asked again only if the sources changed, as in E8b |

## 6. What goes away
`Costs.AddWard` and both calls; the ward filter in `TriggerTargetOptions`; the payments in `CommitTriggerPlacement`; `CanPayWards`, `WardsOf`, `TriggerWard`; the ablations `IgnoreWard`, `WardsOneByOne`. `TargetOption.WardCost` and `PermanentView.WardCost` stay as information: the sum the player will be asked for, extra triggers included. No code may refuse or filter on them.
Consequence: `Payable`, `Affordable` and the offered targets no longer depend on ward.

## 7. Preview (I24)
Ward triggers in a preview like any other. The payer's default is yes with the suggested sources, named in `Choices`, as for other payments. Sentinel's draw is left out and flagged, as every draw is.

## 8. Esper Sentinel's trigger: "their first noncreature spell each turn"
- `trigger.nth: 1` on `castSpell`: the spell is the caster's Nth this turn among those matching the trigger's `source`.
- The count must include spells cast before Sentinel arrived (ruling 2021-06-18) and countered ones. So it is kept per player in state: the definition ids cast this turn, added by the applier from `SpellCastEvent` and cleared where `SpellsCastThisTurn` is. No new event field, no log reader. Matching uses `CastSpellCandidate`'s view of each definition.
- A copy isn't cast. An artifact creature is a creature spell. An Adventure counts as what was cast.
- X = Sentinel's power as the ability resolves, or as it last was on the battlefield (`statOf` power of `source`).

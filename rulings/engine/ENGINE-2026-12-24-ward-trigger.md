# Engine ruling: ward as a real triggered ability, and Esper Sentinel

Date: 2026-12-24 · **Builder model: Opus. Reviewer model: Opus** (START §10.1: targeting, pause and resume, new DSL shapes). **Walkthrough: written, `notes/ward-walkthrough.md`.** **Both checked 2026-12-24 by a second Opus session against the CR, the Wizards rulings and the engine code, and corrected: go.** The builder starts with code and writes no walkthrough of its own.
Advances: ROADMAP milestone 3; closes the known rules gap `notes/ward-gap.md` (user, 2026-12-23).
**Starts after E10 is merged.** Not beside it: see "After E10". Base read: engine `943064d`, 0.3.58, DSL v0.41.
Tests, random games, process and report: `notes/engine-slice-checklist.md`. Only what is special to this slice is below.

**In plain terms:** today ward is a surcharge, so you can't even target a warded creature unless you can pay at once. After this slice you may always target it; ward then goes on the stack, and you pay or lose the spell. One new card works (Esper Sentinel, Samurai), and three that already count as working start following the rules. What could go wrong: the wrong player is asked, or the wrong spell is countered.

## Cards
| Card (deck) | Today | After |
|---|---|---|
| Brotherhood Regalia (Dain, Frodo) | passes, ward as a cost | real ward {2} |
| Thorin Oakenshield (Dain) | passes, ward as a cost | real ward {1} on artifacts and creatures |
| Thran Power Suit (Frodo) | passes, ward as a cost | real ward {2} |
| **Esper Sentinel** (Samurai) | not supported | **new: +1 deck line** |

**Why Esper Sentinel fits:** "unless that player pays {X}" is ward's own payment step (118.12a) with another effect behind it. Only its trigger is extra. Probed with `check-card` on 0.3.58: an opponent's noncreature `castSpell` trigger that draws passes; "first each turn" and "unless" are unknown fields, and `pay` has no field for another player.

**Bug found while probing, fixed by this slice:** a creature with two ward {2} Equipment is charged {2} in all, because equal grants are merged. Regalia and Power Suit are both in the Frodo deck. D69 says the wards are added up.

## Build, in this order
1. **The payment by another player** (walkthrough §3, §5), then **countering by stack id** (§4).
2. **Ward triggers** (§2), and in the same commit the shortcut goes (§6), so no commit charges twice or not at all.
3. **Esper Sentinel** (§8). DSL, in the open v0.42 unless it was handed off:
   - `trigger.nth` (whole number from 1), `castSpell` only.
   - `unless: {"player": "triggerPlayer", "pays": {"generic": <number or amount>}}` on a trigger's only effect, `draw`. Anywhere else refused by name. Leave room for `"player": "targetController"` ("counter target spell unless its controller pays": the only blocker of about 40 cards, not in this slice).
   - Ward's own schema doesn't change. A ward cost other than mana, and two printed wards on one card, stay refused by name.
   - `check-card` must drive the trigger: an opponent casts a noncreature spell, once paying and once not.

If the session runs short, drop step 3 whole. Steps 1 and 2 are not optional and belong together.

## Required tests
**User's test, 2026-12-23:** an attack trigger targets a creature with ward while its controller has no floating mana but enough untapped lands. Paying lets it resolve; declining counters it. Do it for a spell and an activated ability too.

| Case | Expected | Source |
|---|---|---|
| Nobody could pay | the target is still offered and legal; the spell is countered, its costs stay paid | 601.2c, 701.6b |
| One spell, two warded permanents, one ward paid | countered | ruling 2021-04-16 (Bronze Guardian) |
| Regalia and Power Suit on one creature | two triggers, {2} each | ruling 2021-07-23 (Plate Armor) |
| Thorin's ward on an artifact creature | one trigger: one grant is one instance, however many of its types match | ruling 2023-06-16 (Radagast, Wizard of Wilds) |
| Thorin's ward on a Dwarf, with Bifur's story | two triggers, each paid by itself | 603.2d; ruling 2026-06-29 (Bifur) |
| The creature loses ward, or leaves, before ward resolves | still pay or be countered | 113.7a; rulings 2021-04-16 (Bronze Guardian), 2024-03-08 (Cathedral Acolyte) |
| The creature gains ward after it became a target | no trigger | ruling 2021-07-23 (Hall of Storm Giants) |
| Your own spell on your own warded creature; a stolen warded creature | no trigger; triggers for its new controller's opponents | 702.21a, I23 |
| An effect that affects the creature without targeting it | no trigger | 115.10a |
| A copied spell, targets kept and changed | ward triggers for the copy's controller | ruling 2010-06-15 (Dormant Gomazoa) |
| Two abilities of one source on the stack, one targets the warded creature | only that one is countered | 701.6a |
| Paying by sacrificing a Treasure | works; triggers it causes wait until ward has resolved | 605.3a, 603.3 |
| The payer leaves; ward's controller leaves, while asked, and while a sacrificed source waits on a replacement choice | walkthrough §5 | 800.4a, 800.4f, 608.2b |
| Sentinel at power 0 or less | asked at {0}, may decline; you draw | ruling 2021-06-18 |
| Sentinel gone when it resolves | last known power | ruling 2021-06-18 |
| A noncreature spell was cast before Sentinel arrived; two opponents on one turn | no trigger for that opponent; one for each opponent | ruling 2021-06-18; 603.2c |

**Tests that pin the shortcut are rewritten to the rule, never deleted,** and named in the report: `Test_702_21_Ward_AddedCostAndPayment`, `Test_CM_WardAfterTheFloor`, `Test_MP_Cast_WardOnTarget_TapsWhilePaying`, `Test_B2_WardOnTriggerTarget_PaidAtPlacement_UnaffordableRemoved`, `Test_E9b_Hammers_EveryWardIsPaid`, `Test_E8a_Row2_ThorinWard`, `Test_E8a_Row10_Ward`, `Test_I23_Protection_StolenWardCreature`, and any other that fails for this reason.

**Random games avoid ward today:** `FuzzTests` skips targeted spells while a warded permanent is out (`wardOut`), `LeaveTests` does the same, and `PlayerSurfaceTests` excuses `ward:` refusals. Remove all three. Count wards paid and wards that countered something; neither may be 0 over the 1,000 games.

## Code map entries
`keyword ward`, `trigger becomesTarget`, `trigger castSpell`, `effect pay`, `effect counter`, `effect copySpell`, `effect draw`, `static extraTrigger`. Not in the map, search the name: `AddWard` (Costs.cs); `TriggerTargetOptions`, `CommitTriggerPlacement`, `PlaceTargetGroups` (Engine.cs); `AskResolutionPay` to `RecheckResolutionPayAfterLeave` (EngineE8b.cs); `RecheckEffectChoiceAfterLeave` (EngineDiscard.cs); `CanPayWards` (EngineE9b.cs). New code goes in `EngineWard.cs`.
`docs/INVARIANTS.md`: read it whole, this is a commit-path slice. Most at stake: I3, I4, I7, I8, I15, I18, I21, I23, I24.

## Records
- DECISIONS: a new entry that replaces the ward parts of D29, D69, D70 and D92; ward leaves O-60. O-44: the copy half closes, changed targets stay open (no effect in the engine changes targets).
- DECISIONS, two declared approximations: nothing is asked when the spell is already gone, **for mana costs only: a ward cost that isn't plain mana must be asked (118.12a)**, and write that limit beside the shortcut (below); ward is read when the spell has been cast, not when its target is chosen (walkthrough §1).
- INTERPRETATIONS: a copy makes its target "become the target" (level 2, the ruling above). Correct INT-24: its copy sentence, and the moment (601.2c, not 601.2i).
- `PLAYER_API.md`: `WardCost` is information, not part of a price; `OptionalEffectRequest.Cost`; a payment can be asked of a player who doesn't control the ability. PlayerApi: next minor.
- For Play's next re-pin: bots must answer "pay {N}?" for their own spell. The current bot avoids warded targets, which stays legal.

## After E10
No rules conflict: E10 leaves ward, target offers and payment on resolution alone. Both change `AbilityEffect`, the DSL tables, the manifest check and the random-game rotation, so building them side by side costs merges for no gain, and only one thread changes the engine at a time (user, 2026-12-23). E10's rule that an event reference its event doesn't supply is refused applies to `triggerPlayer` here: `castSpell` supplies it.

## Judged by the user, 2026-12-24: one shortcut
**The spell is already gone when ward resolves** (countered by something else, or by a first unpaid ward). The rules let the player pay even then: 118.12a makes it "that player may pay", with no condition, and Wizards says the same where paying is just as pointless (a spell that can't be countered: "you may still pay the ward cost", 2023-04-14, Lithomantic Barrage). No ruling names this exact case. The engine won't ask, to save a useless question. Nothing is lost: the player had priority just before and could have made mana or sacrificed a Treasure then. **Approved by the user, 2026-12-24, for mana costs only.** A ward cost such as discarding, sacrificing or paying life can matter by itself, so for any ward cost that isn't plain mana the engine must ask, also when the spell is gone. In this slice every other ward cost is refused by name, so none reaches this point; whoever adds one owes the question. If one does get in here, it asks.
Everything else above has a rule number or a Wizards ruling.

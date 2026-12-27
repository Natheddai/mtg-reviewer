# Walkthrough: casting a card while something resolves

Date: 2026-12-24 · For `rulings/engine/ENGINE-2026-12-24-cast-while-resolving.md`; row numbers are that ruling's. Read from engine `943064d`. **Both checked 2026-12-24 by a second Opus session against the CR, the Wizards rulings and the engine code, and corrected: go.** The second session read the code and didn't repeat the prototype. Later slices have changed `BeginCast` and what follows: §0 says how; follow their shape, keep the rules here.

## 0. What the earlier slices left (0.3.65; added 2026-12-24 by the play-from-exile reviewer, read in the code)
- **Every function this page and the ruling name is still there.** The questions of a cast come from `ContinueCastChoices` (`EngineCastChoices.cs`): modes, the way to pay, the gift, X, then targets. They work on the card's id and don't ask where it is. `FreeSpell` (`EngineE9a.cs`) is the "free with a commander" way; yours is another reason for the same total.
- **A third way back, new since convoke and Auras:** `RunCastPay` looks once more before anything is paid (`CastStillPayable`) and can take the cast back (`ReverseCast`): it logs a `PriorityResetEvent`, sets `_castReversed`, and `SubmitMana` then clears `Pending` and calls `AutoAdvance`. With `Then` none of that may happen: back to the question of §3, as for a cancel. The mana made stays in the pool. It can also come from a resume after a pause, where `SubmitMana` is not on the way. Test it with the board of `Test_PlayExile_CastsThatFail` (`p_cradle`, `p_spawn`).
- **§5's trap about the caster leaving** is closed for the first pass: `CastStillPayable` asks that the caster lives and the card exists. Not for a second pass: after a discard that paused, `Checked` is set and it isn't asked again. Look there, and run `Then` once.
- **`CastTail`** also queues the mana riders (`QueueSpentRiders`) before its `PriorityResetEvent`: keep them, they wait like cast triggers.
- **What one effect hands to the next** goes through `HandOn` (`EnginePlayFromExile.cs`), as `exileTop` does with its cards. The declined or cast flag of §3 can go the same way.
- **Row 3:** `PlayableOutsideHand` is the one answer for offers from exile. Mosswort's card is not one of them: grant no `PlayPermission`, or it could be played at any later time. What you can use is the land play from exile: `PlayLandTail` counts it.

## 1. What was tried
A throwaway prototype (not kept): an effect in a list asks for a hand card, enters the normal cast at `ChooseCastTargets` with the way "free", and `CastTail` goes on with the rest of the list instead of giving priority. Played with a sorcery and with an entry trigger, casting a {4}{G} creature:

| Tried | Result |
|---|---|
| draw, then free cast; free cast, then draw; the same from a trigger | works: the new spell lies on top, the first card finishes under it, is removed by its stack id, and the new spell resolves next |
| free cast, then a list entry that asks something (a scry, a second free cast) | **wrong:** the cast is committed, but the answer is refused with "Cast replaced (… never reached the stack)" |
| cancel at the payment | **wrong:** the caster gets priority in the middle of the resolution; after passing, the sorcery resolves **again from the start** and draws a second time |
| cancel while `State.PriorityPlayer` is another player | **exception** in `SubmitCancel` |
| the caster leaves at the payment | the game goes on, but the staged run is left behind |
| another player leaves at the payment | works |

So the idea holds, and the work is in the ways back. Not tried: targets, additional costs, a 616.1 pause, activated lists, previews.

## 2. Order of events
| Step | What happens | CR |
|---|---|---|
| 1 | The list reaches `castFree`. The limit is read once | 608.2h |
| 2 | Work out what can be cast. Nothing: go on, no question | 608.2d |
| 3 | **Question:** one of these, or none | 608.2g |
| 4 | The usual cast questions: modes, gift, targets, discard, sources, payment | 601.2b-h |
| 5 | Commit as today; `SpellCastEvent`; cast triggers are queued, not placed | 601.2i, 603.3 |
| 6 | The rest of the list, then the first card's own end | 608.2g, 608.2n |
| 7 | Only now `AutoAdvance`: state-based actions, triggers, priority to the active player | 117.5 |

The new spell's `StackItem` is above the resolving one from step 5 on. `ApplyResolved` removes by id, so that is fine. `State.Stack[^1]` is read in one place, where a resolution starts (checked at `943064d`); look again for new ones.

## 3. The question
A new request, `FreeCastRequest`: options of (card id, definition id, printed mana value), so an adventurer card gives up to two options; the answer is an index, or none. It replaces the yes/no of `optional`: `RunAbilityEffects` asks that question before it reaches the effect, so except `castFree` there, or the player is asked twice. Declining sets `LastOptionalDeclined`, casting clears it, in the run that the staged `AbilityEffectsTail` carries (as `DeclinePayment` does).
One helper says what can be cast. It is the check `BeginCast` makes, with these differences:

| Check | Here |
|---|---|
| zone | in the caster's hand (row 3: the linked exiled card) |
| timing (`CanCastNow`) | skipped |
| `CastProhibited` | kept |
| land, unsupported card | never |
| filter and limit | on the half being cast, by its printed mana cost with X = 0 |
| targets, modes | at least one legal way |
| discard cost | payable; the card itself doesn't count |
| price | the free total: `Costs.SpellTotal(…, free: true)` with `CastAffordable`. No commander tax from hand |

Offer and acceptance ask the same helper, so they can't disagree. If only the choice of target makes it unpayable, `SubmitTargets` refuses that target, as today.
Hand cards are hidden: the request goes to the caster only, and the logged decision is redacted for the others as for other choices from a hand.

## 4. The way back
`PendingCast` gets the staged run (`PendingEffectChoice`) as a field, unset for a normal cast. That one field says "this cast belongs to a resolution". Everything below reads it.
- **Cancel** (734.1): drop the cast and ask the question of §3 again from live state. No priority, no exception, nothing logged but the decision. The list doesn't run again. The check on `State.PriorityPlayer` is only for normal casts.
- **Alternative costs:** the way is fixed to "free"; `SpellChoice` isn't asked. X is fixed to 0 in the {X} slice's field, not asked.
- **Ward:** nothing to do once ward is a trigger.

## 5. The way forward
`CastPayTail` and `CastTail` carry the continuation (`Then`, the list's `AbilityEffectsTail`), left out when unset. It must travel in the tails, not in an engine field: a sacrificed Treasure or a discard may pause on a 616.1 choice, and the rest runs at the resume (I18).
- `CastTail` with `Then`: `SpellCastEvent`, **no** `PriorityResetEvent`, then `RunTail(Then)`.
- **Trap, the cast that never happens:** `CastTail` has `RunOnSkip` false and an `AppliesTo`. If a replacement sends the card elsewhere on its way to the stack, the tail isn't run, and the first card would never finish. `Then` must run in that case too, without `SpellCastEvent`. No deck card does this; test it with a made-up replacement, or say why it can't be built.
- **Same trap, the caster leaves during a pause in the payment:** `RebuildProposed` gives nothing and the tail runs for a player who is gone. `RunCastPay` has no check for that: it goes on to pay and to move a card that has left the game, and `MoveZone` throws on a missing object (read, not run; a normal cast has the same path). Check at the start of `RunCastPay` that the caster is still in the game and the card still exists; if not, no cast, and `Then` runs once. Test it with and without `Then`; if a normal cast throws today, report it as a bug found.
- **Trap, `SubmitMana`:** after the commit it reads `_castMove`, sets `_cast` and `Pending` to null and calls `AutoAdvance`. With `Then`, the list has gone on inside the commit: `Pending` may hold a new question and `_cast` even a new cast. Clear `_cast` **before** the commit, and afterwards return when anything is pending, as `AfterResolutionPay` does. Its two "Cast replaced" refusals must not be reached with `Then`: by then things are committed, so the answer is a success. Test it with a question after the cast and with two casts in one list; the loader refuses two, so build that test's list in code.
- The same end is reached from the resume after a pause: one helper for both. (`SubmitManaSources` never commits; it always goes on to the payment question. Check that this still holds after convoke.)
- `AutoAdvanceCore` returns early only for the request types it lists. Add the new one there, and to `ValidateState`'s staging guards.

## 6. A player leaves
| Who, when | What happens |
|---|---|
| the caster, at any question | drop the cast, run the continuation as `RecheckEffectChoiceAfterLeave` does (INT-11); their items are gone, and `ResolveSpellTail` and `ResolveTriggerTail` already check that. Set `ran`, or `LeavePlayer` adds a priority reset |
| the caster, during a pause in the payment | §5, the trap about leaving |
| another player, at the question of §3 | work out the options again; same list: same request; none left: go on |
| another player, at targets | `RecheckTargets`; no target left: back to §3, not to priority |
| another player, at sources or payment | `RecheckPaymentAfterLeave`; no longer payable: back to §3 |

`LeavePlayer` looks at `_cast` first and `_effectChoice` later. Only one of the two may be set, or the run is handled twice or not at all.

## 7. Buster Sword's number
The trigger carries the damage as its amount (E10 step 2); the limit reads `eventAmount` from the run. `check-card` accepts `eventAmount` on this trigger today, but the value is 1, so a passing card proves nothing: play it with 5 damage. Only the damage to that player counts.

## 8. Previews
`castFree` reads the hand and asks a question, so a preview stops there: add it to `ReadsHiddenOrRandom`, and don't offer a cast in the sandbox (I24). `Describe` prints the sentence with its filter and limit.

## 9. Mosswort Bridge (row 3, only if it can be finished)
**Replaced by `rulings/engine/ENGINE-2026-12-25-hidden-cards.md`.**
- **Hideaway:** `lookTop` with a new destination, exile face down, exactly one card (all there is if the library is short, 609.3), the rest on the bottom at random, through the one move path (I5, I6).
- **Face down:** a flag on the exiled object, and the list of players who may look. The list starts with the player who exiled the card and the Bridge's controller (usually the same; 406.3, 702.75a) and grows when its controller changes (logged, so replay needs no guess). It stays when the Bridge leaves (406.3). `ViewFor`, `VisibleTo`, `Redact` and the logged look must all hide the card from everyone else, its owner included; extend the non-interference test, with an ablation that shows it to all.
- **Link:** an `ExileLink` from the Bridge to the card (607.2a) that isn't a return link. The ability on the stack still reads it when the Bridge has left.
- **Condition:** `compare` in an effect's `if` refuses `>=` and is for spell and triggered lists only (probed). It needs a total of power on the battlefield, on resolution, in an activated list. It is not an `activateIf`: activating with less than 10 power is legal.
- **Playing:** turn the card face up (406.3a), then §2 with `from` the link. A land: `PlayLandTail`'s count without its priority reset, only on your own turn with a land play left. Taken back: face down again, with the same people allowed to look. So turn it up in the commit and show it only to the player until then.

## 10. Tests besides the ruling's cases
| Case | Expected |
|---|---|
| Ablations: priority given after the cast; list started again after a cancel; timing checked; increases skipped; limit read as 1 | each fails, named |
| Cancel at each question (modes, targets, discard, sources, payment), then decline | the draw happened once, hand and library as before the cast, first card finished |
| Cancel, then cast another card | one `SpellCastEvent` |
| Free cast paid partly with a Treasure whose sacrifice pauses on two replacements, both orders | the list goes on after the resume, once |
| Big Score cast free, its discard pausing the same way | same |
| Expertise with Rule of Law in play, itself the first spell this turn | nothing offered; the draw stands |
| Sram, Erebor Flamesmith or Vanquisher's Banner with a free cast | one trigger, above the free spell |
| Expertise that kills its caster by drawing from an empty library | the free cast happens, then the player loses, replay equal |
| Every leave case of §6, three players | no exception, no staged run left, nothing resolves twice (`TestOnResolveStart`) |
| Glóin the Mighty with a limit between its two halves | only the half that fits is offered |
| A preview of the resolving card | no hand card named, state unchanged |

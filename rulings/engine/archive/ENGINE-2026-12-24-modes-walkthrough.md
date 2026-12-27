# Walkthrough — modes, overload, gift, flashback

Date: 2026-12-24 · Written by the reviewer who wrote `ENGINE-2026-12-24-modes-cast-choices.md`, from engine `cbe54f5` (on `main` as `943064d`). Row numbers are that ruling's. **Design only; no code was tried.** Checked against the code and corrected by a second session, 2026-12-24. Ward is merged (0.3.60, D94): ward is no part of a price or of what is offered, and a payment on resolution now carries the whole pending choice (`ResolutionPayTail.Choice`), because the payer can be someone other than the ability's controller. Follow that shape, keep the rules here.

## 1. Order of the announcement (601.2b-h)
| Step | Today | After |
|---|---|---|
| Modes (601.2b, 700.2a) | none | **first question**, before the way to pay |
| Way to pay (118.9a: one only) | `AlternativeCostRequest`, `free` or `printed` | also `overload`, `flashback` |
| Optional extra cost | none | gift: no, or one opponent |
| Value of X | none | nothing yet; the {X} slice puts its question here |
| Targets (601.2c) | one request, one target word | one request per chosen mode that has a target word, in printed order |
| Total cost, mana, payment (601.2f-h) | `ContinueCastCosts` | also asks which creature flashback taps |

Each answer goes into `PendingCast` or `PendingActivation` (engine memory). **Nothing is logged before the commit**; cancel or a refusal leaves no trace (I15).

**Three checks run before the first question** and would refuse too early: `BeginCast` ("needs a legal target"), `CastableNow` (the offer) and the affordability check at the start. Each must ask "is there a legal and payable choice of modes and way", so overload works with no creature in play and flashback with no mana. `SpellTotal` knows the way only as `free` yes or no: make it the base cost of the chosen way. The {X} slice needs the same.

## 2. One "as chosen" view
E9a already has the pattern: `AsChosen(activation, ability)` returns the ability as the answer leaves it. Extend it, and give spells the same helper, `SpellAsChosen(def, choices)`:
- **Modes:** the effects of the chosen modes, in **printed** order (608.2c), whatever order they were picked in.
- **Overload:** every effect whose selector says `mode: target` says `mode: each`; no targets are required (702.96a-b). "Its controller" then means each affected object's controller.
- **Gift:** when promised, "the chosen player draws a card" is put before every other effect (702.174j).

**Every place that reads a spell's or an ability's targets or effects on the stack goes through this view:** offers, target options and validation, both checks in `ResolveTop`, `ResolveSpellList`, `ResolveActivated`, copy targets, `Describe`, the stack view, previews, `ValidateState`. A search for `Cards.Get(` and `Cards.TryGet(` near a stack item finds most; also search the four fields that say what a spell targets: `TargetsRequired`, `NeedsTargets`, `AnyNumberOfTargets`, `SpellTargetWord` (among them `ResolveTop`, `ResolveSpellList`, `SubmitChooseCopyTargets`, `CopyTargetsNeeded`, `PlayerApi.cs`). One missed reader is the likeliest bug here.

The stack description shows the chosen modes only. The card's own text still shows all.

## 3. What is remembered
`StackItem`, `SpellCastEvent` and `SpellCopiedEvent` each carry: chosen mode numbers, targets per mode, way paid, gift opponent. Left out of the JSON when unset, so old logs and hashes stay the same. For an activated ability, the committed `Effects` list already travels with the item: commit the chosen effects, plus the mode numbers for display.
The log states the facts; applying it never reads the card (I3, I4). `CastTail` must carry them across a pause, as it does `ManaRiders`.

**Copies (707.10):** all four are copied. Two places create `SpellCopiedEvent`: `CommitStagedCopy`, and `ResolveTop` when targets are kept. Both must pass them. A copy with new targets asks once per targeted mode; an empty answer keeps that mode's targets (INT-13), and so does a mode with no legal new target. A copy of an overloaded spell asks nothing. A copy of a flashback spell ceases to exist (707.10a).

## 4. New questions
- `ChooseModesRequest`: source, ability index or spell, least and most, options (number, sentence, may be chosen, why not). Answer: the numbers, each at most once. **Always asked**, also with one legal mode, so the player sees what the spell will do.
- `GiftRequest`: the living opponents, or none.
- Both cancelable, additive in PlayerApi. A preview runs on a fork (I24), takes the first option it can afford and names it in `Choices`.
- Offer: a modal spell or ability is on offer when enough modes are legal **and** some legal choice is payable. The refusal says which is missing.

## 5. Resolution
1. Recheck each mode's targets with that mode's own rule. If the item has targets and **all**, over all modes, are illegal: it doesn't resolve (608.2b).
2. Run the chosen modes one after another, each as its own `AbilityRun` with its own targets, chained by a tail so that a pause in the first resumes into the second (I18). A mode whose targets are illegal does what doesn't need them.
3. State-based actions wait until all modes are done (704.3).

Make modes effect lists: `destroy.targetArtifact` and `destroy.targetEnchantment` pass as whole spells today but not in a list. Add them to `EffectListShapes`, rather than keeping a second path for one-effect modes.

## 6. The single pieces
- **Any graveyard (row 1):** `GraveyardTargetOptions` and `GraveyardTargetLegal` look only in the controller's graveyard and require the controller to own the card. The selector's `controller` decides instead; none means every graveyard. Cards already built keep `controller: you`.
- **Equipped creature (row 2):** the host is read as the effect applies; if the source left, from its last known information (608.2h). `LastKnownInfo` records what was attached **to** an object, not what it was attached to: add that. The same creature must still be there (400.7).
- **Prevention (rows 3, 6; ruling step 1 first):** `CreateSpellShields` already gives a spell's damage replacement a life of one turn, but it belongs to the whole card and names one recipient. Played: with it on you, your attacking creature still died. Make `preventDamage` an effect in a spell's list, with: recipients (you, or permanents by selector read **when damage would be dealt**), combat only or all, and the source's colour (read then too, last known if the source is gone). It uses the same entry and the same single hook (I6, I11). Write recipients and colour **into the logged entry**: `SourcePasses` reads its filter from the card's definition, which can't know a colour chosen on resolution (I3). "All" is never used up: only a fixed amount counts down (615.7).
- **Must block (row 3):** a requirement is now a fixed pair, blocker and attacker. Add an entry "every creature able to, controlled by an opponent of P, blocks A this turn", expanded to pairs in `BindingRequirements` at each declaration. It ends at cleanup, and when A leaves (400.7). With one such attacker every pair is a different blocker: all that can block must, subject to the attacker's minimum. Above 8 pairs `RequirementMaximum` goes greedy, which is exact here; it is an approximation only when several attackers compete and one has a minimum above 1. Write the `_decisionNote` only then. Two such attackers: a creature can obey only one, unless it can block more.
- **Winds (row 4):** the exiles are one group. Then count per last controller; each player searches for up to that many basics, in APNAP order (101.4, 701.23i). `StartSearch` places and shuffles for one player at once, so this needs a step that collects every answer first. The lands enter as one group (tapped), then each shuffles, also a player who found nothing.
- **Hexproof player (row 5):** new state on the player, until end of turn, read wherever a player is a target option, including triggers and "any target". Not a keyword on a permanent.
- **Flashback (row 6):** the graveyard offer exists for `PlayPermission`. The keyword is a second reason to offer, with the way fixed to `flashback`; `AddGraveyardCastOffers` walks the permissions only, and `BeginCast` asks `GraveyardCastAllowed`. If both reasons apply, ask which. Exile instead of any other zone: a replacement on the spell itself, at the single hook (I6), in `MoveSpellToGraveyardOrCeasePausable`, which resolving, fizzling and countering all use. That method gets only the object's id, so "flashback was paid" must be readable from the spell on the stack. With another graveyard replacement, 616.1 applies: test both orders.
- **Tapping a creature as a cost (row 6):** choose it like a sacrifice cost (`AbilityCostChoiceRequest`, new kind `tap`), untapped at payment. If it was also tapped for mana in the same cast, the cost can't be paid: leave it out of the mana sources once chosen.

## 7. Tests to add to the ruling's cases
| Case | Expected |
|---|---|
| Ablation: copy forgets its modes; a reader uses the printed card | fails, named |
| Pause in the first of two modes (616.1) | second mode runs after the answer; replay equal |
| Made-up "choose two" with two targeted modes, same creature for both | allowed (115.3); one illegal, the other still works |
| Cancel after modes, gift and target | hand, mana and log as before |
| Two modes target the same creature with ward {2} | one ward trigger; not paid: the whole spell is countered |
| Two modes target two creatures with ward {2}, one ward paid | two triggers; the whole spell is countered (ruling 2021-04-16, Bronze Guardian) |
| Mode picked, then answer with a wrong, doubled or illegal number | rejected, question stays |
| Gift and an extra cost increase | both apply |
| Flashback spell countered; copied | card exiled; copy gone, card still exiled later |
| Two shields in one turn, one combat only | each does its own part |

# Walkthrough: playing cards from exile

Date: 2026-12-24 · For `rulings/engine/ENGINE-2026-12-24-play-from-exile.md`; row numbers are that ruling's. Read from engine `943064d`. **Design only; no code was tried.** Checked and corrected by a second session, 2026-12-24. Later slices have moved some code: §0 says where; elsewhere follow their shape, keep the rules here.

## 0. What ward, modes, {X}, convoke and Auras left (0.3.64; added 2026-12-24 by the Auras reviewer, read in the code)
- **Every function this page names is still there,** and the four gaps in §1 are still open. `stats` in a count's selector is still refused (probed).
- **The questions of a cast** come from `ContinueCastChoices` (`EngineCastChoices.cs`): modes, the way to pay, the gift, X, then targets. They work on the card's id and don't ask where it is, so a card in exile goes through unchanged once `BeginCast` lets it in. Modes' flashback isn't built: Norika's is still the only permission from a graveyard.
- **A cast can be taken back just before it is paid** (`ReverseCast`): the card hasn't moved yet, so it stays in exile with its permission. One test, with the board of `Test_Rv_C`.
- **Entry choices** (§6): the kind `enchant` is not in the pass but after it (`Auras.Entry`), always the last question. `word` belongs inside the pass, beside `creatureType` and `color`. When a player leaves and the 616.1 order is asked again, the entry answers are asked again too, all but the copy choice; nothing to do for `word`.
- **A Siege that enters as a copy** (§6): its triggers already come from the copied card; after the ruling's step 0 so do copied static and replacement abilities.
- `InTurnOrder` sorts cards that **return** to the battlefield. `exileTop` moves one player's cards: don't use it.
- `ExileLink` and `LinkedReturnStep` (§5) are as they were.

## 1. What exists
`PlayPermission(ObjectId, Player, Rule, FromGraveyard, UntilEndOfTurn)` in state already lets a player cast an exiled card (an Adventure, 716.3d) or a graveyard card (Norika). It is granted and ended by logged events, and disappears when the card changes zone (`DropPermissions`, 400.7). Extend it; don't build a second store.

Four things it can't do today:
| Gap | Where |
|---|---|
| A land is never offered or accepted from exile | `ValidatePlayLand` asks for the hand; `EmitPriorityRequest` lists lands in hand only and skips `IsLand` for permissions |
| An Adventure is never castable from exile | `BeginCast`: `!asAdventure &&` before the exile test |
| Only two durations: this turn, or as long as it stays | `UntilEndOfTurn` |
| A player who leaves keeps their entries | `ApplyPlayerGone` doesn't touch `PlayPermissions` |

## 2. The permission
Add to `PlayPermission` and its granted event, all left out of the JSON when unset so that old logs and hashes stay the same:
- `Play`: lands and Adventures too. Unset for the two old uses, which keep their behaviour.
- `Until`: `nextTurnEnd` or `nextEndStep`; "this turn" stays `UntilEndOfTurn`.
- `GrantedTurn`: the turn number, for `nextTurnEnd`.

| Duration | Ends | Rule |
|---|---|---|
| this turn | cleanup, as now | 514.2 |
| `nextTurnEnd` | cleanup of a turn whose active player is the permission's player, with a turn number **above** `GrantedTurn` | 514.2 |
| `nextEndStep` | in `GoToStep`, right after the step event when that player's end step begins, **before** `FireDueDelayed` and `FireStepTriggers` | 500.4 |

Never work out the ending turn in advance: extra turns and players leaving change it. A permission granted during the end step is granted after that step began, so it lasts to the next one without a special case.
`ApplyPermissionEnded` insists on `UntilEndOfTurn` today; let it match the entry that is ending. When a player leaves, drop their entries in the fold.

## 3. Offers and checks
One helper answers "may this player play this object from outside the hand, and as what" (land, spell, Adventure). `EmitPriorityRequest`, `BeginCast` and `ValidatePlayLand` all ask it, so an offer and its acceptance can't disagree.
- Land: the same checks as from hand (main phase, own turn, empty stack, a land play left). `PlayLandTail` already counts the land.
- Adventure: `CastAdventure` with the exile card's id. On resolution `AdventureExileTail` exiles it again and grants the old kind of permission to the new object.
- Messages: exile is public, so a named refusal gives nothing away.
- `CommanderKeyIfInCommandZone` looks at the zone, so there is no tax from exile. Test it, don't change it.

## 4. `exileTop`
1. Read the amount once (608.2h). Take that many cards from the top, or all there are (609.3). None: go on with the list.
2. Move them as **one** event group, as the blink's exile does (`OpenGroup`, `ContinueMoves`, `CloseGroupTail`). A 616.1 choice may pause it.
3. In the tail, find the cards by this ability's own logged moves (400.7j), still in exile and cards. Grant one permission each.

`ExiledByPreviousEffect` does step 3 for **targets** only. Give the run the list of ids it took, and look those up. A new method that reads `_log` must respect `SandboxLogFloor` and be listed in `PreviewTests.Test_PS15_LogReaders_Listed`.
Add the effect to `ReadsHiddenOrRandom` and `EffectMovesLibraryCard`: a preview must not show the next card (I24).
Row 3 also needs `stats` in a count's selector (`check-card` refuses it today). Power is read through the layers.

## 5. "At the beginning of your next end step" (row 3)
`DelayedTrigger` holds a fixed turn number. For "your", add a flag: it fires at the first end step whose active player is its controller, from `FireTurnNumber` on. Set `FireTurnNumber` as `MovedByPreviousEffect` does: this turn, or the next one if this end step has begun.

The cards travel in an `ExileLink` with source -1, as Eerie Interlude's do; the trigger names the link. When the trigger resolves: count the link's ids still in exile, end the link, deal 2 times that number to each opponent as one damage event with Dragonhawk as the source (last known information if it left, 608.2h), through the single hook (I6). An object that left exile has a new id, so replayed and re-exiled cards drop out by themselves.
- **Room for the numbers:** `EffectValue` holds the link's id, as Eerie Interlude's does, so the 2 needs its own place. `FireDueDelayed` passes on only `EffectValue`, `Amount`, the target player and the commander condition; anything else is silently lost. Use `Amount`, or add a field (left out of the JSON when unset) and pass it.
- **Trap, the source:** `DelayedTrigger.LastKnown` is taken when the trigger is **created**. If Dragonhawk changes and leaves later, that is too old. Do as `Engine.cs` does for an ability's damage: the live object, else `LastKnownFromLog(source)`. This also covers a Dragonhawk that died before its first trigger resolved, where `MovedByPreviousEffect` falls back to the printed card.
- X = 0, or an empty library: make the empty link and the trigger anyway, as Eerie Interlude does. It then deals no damage (120.8).
- `LinkedReturnStep` ignores links with source -1. Keep it so: these cards never return.
- `ResolveReturnLinked` must not take this link. Use a separate effect, not a word on the old one.

## 6. Khans or Dragons (row 2)
- `instead choose` gets the kind `word` with `options`. It uses the same `EntryChoiceRequest`, asked inside the entry pass (D71), so pauses and copies already work: a permanent entering as a copy of a Siege applies the copied entry and is asked itself.
- Store `ChosenWord` on the object beside `ChosenType` and `ChosenColor`. It leaves with the object (400.7).
- `ifChosen` on a triggered ability is a filter in `EffectiveTriggers`. The ability doesn't exist otherwise (614.12c), so this is not an intervening "if" and nothing is rechecked on resolution. Every trigger scan must go through it; one that reads `def.Triggers` directly is the likely bug (`PlayerApi.cs` does, for sentences only).
- The look-back for "a creature you control leaves" reads the Siege as it was before the event (`DetectLeaveWatchers`), so the word is there for "leaves together". **Trap:** for a permanent's own "when this leaves", `DetectZoneTriggers` builds a bare `GameObject` when the move isn't part of a group, and that has no word. Copy the word into it (put it on `LastKnownInfo`, unset by default), or refuse `ifChosen` on that trigger by name. No deck card needs it.
- Tokens aren't asked for entry choices (O-47), so a token copy has neither ability (607.5a: an undefined choice does nothing). The rules would ask (ruling 2014-11-24). That limit stays; name it in the report.
- `Describe`: the card shows both lines; the permanent's view shows the word, as it shows a chosen type.

## 7. Mystic Forge (row 4, only if it can be finished)
**Replaced by `rulings/engine/ENGINE-2026-12-25-hidden-cards.md`.**
- **Seeing:** `SelfView` gets the top card, filled only while that player controls a permanent with the static. Three places must agree: `ViewFor`, `VisibleTo` (or the refusal text gives the card away, or refuses a legal cast) and `Redact` (previews keep that one card). The non-interference test must treat it as visible to its owner and still hidden to everyone else; add an ablation that shows it to all.
- **401.5** needs no code: the engine moves the card to the stack only when the cast commits, so the top card stays the one being cast until then. Test it.
- **Casting:** a rule static beside `castAsThoughFlash`, with a spell filter "artifact, or no colours". Neither "colourless" nor `colors` inside `anyOf` exists for spells today: add one word for it. The helper of §3 asks it for the top card, for each half of an Adventure by that half's own characteristics. Never for a land.
- The static is read when the cast begins. The commit must not ask again (601.3).
- The activated ability is `exileTop` 1 without `play`.

## 8. Tests besides the ruling's cases
| Case | Expected |
|---|---|
| Ablations: no expiry at each of the three moments; land play not counted; every ability exists whatever the word; the later trigger counts cards by name, not id | each fails, named |
| Cori used at the cleanup boundary: on your turn, on the opponent's turn before yours, with an extra turn | ends at the right cleanup |
| Two Coris in one turn | two cards, two permissions, each playable; one land play between two lands |
| A land from exile with an "enters tapped unless" choice and an enters trigger | as from hand |
| The exiled spell is countered, or fizzles | graveyard, no permission left |
| A cast from exile cancelled at targets or at payment | card in exile, permission intact, log unchanged (I15) |
| Dragonhawk: 3 exiled, one land played, one spell cast, one left | 2 damage to each opponent |
| Dragonhawk attacks twice in a turn (extra combat) | two triggers, each with its own cards |
| Dragonhawk's controller leaves before the end step | no trigger, no permission, replay equal |
| A Siege changes controller; bounced and cast again | same word; new choice |
| Bofur exiled by Cori on your turn, its instant half cast on an opponent's turn | allowed; then the creature from exile, on your turn, with no time limit |
| Dragonhawk, as a made-up copy with printed lifelink, dies before the end step | the later damage still happens and gains life |
| Preview while `exileTop` is on the stack | no card named |

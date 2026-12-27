# Engine ruling: prepared creatures (Lorehold Archivist // Restore Relic)

Date: 2026-12-26 · **Builder model: Opus. Reviewer model: Opus** (casting, copy, the DSL schema). **This page is also the walkthrough:** no second one and no stop before code. Where the code contradicts it, stop and say so.
Advances: ROADMAP milestone 3, slice 12 of `notes/engine-order.md`, the last deck card (Dain 1). Read and probed at engine 0.3.80; checked again at 0.3.81 (PR 58, Sagas), which it still fits: line numbers updated, one case added. Starts after slice 11 is merged. Tests, random games, process and report: `notes/engine-slice-checklist.md`.

**In plain terms:** Lorehold Archivist carries a spell inside it. When it becomes prepared, a copy of that spell waits in exile, and whoever controls the creature may pay for it and cast it once. The spell exiles an artifact or creature card from your graveyard and makes a token copy of it. What could go wrong: a copy that stays after the creature is gone, one that can be cast twice or for free, or a creature that can't be prepared again.

**One build session.** **General:** the compiler counts 67 cards with this layout. Build the layout and the two ways to become prepared (rows 1 to 3) for all of them, not for this card.

## Order of work
| # | What | CR |
|---|---|---|
| 1 | The layout `prepare`: a card with a prepare spell | 723.1 to 723.4 |
| 2 | "Becomes prepared", the copy in exile, casting it, unprepared | 723.3a to 723.3d, 704.5e, 601.2i |
| 3 | "This creature enters prepared" | 723.3a |
| 4 | "If there are N or more [types] cards in your graveyard" as an intervening "if" | 603.4 |
| 5 | **Restore Relic**, then the whole card | 608.2b, 707.2 |

**Drop first:** row 3. The rest is one card and never drops in part: the layout stays refused by name until rows 1, 2, 4 and 5 work.
Text: `relay/engine-card-data-20261127/cards.jsonl`. Rulings (19, all of 2026-03-20): `python3 tools/card_rulings.py "Lorehold Archivist"`.

## Magic rules (exact)
**The card**
1. In every zone it has only its normal characteristics: a creature card, mana value 3 (723.4). It is one card (723.2c). From a hand, or wherever a card may be cast from, only the creature can be cast (723.3). The spell's colours count for the colour identity, which the card file gives.
2. The prepare spell is part of the copiable values (723.2b): a token copy or a Clone has it too, but isn't prepared; that is a designation, not copied.

**Prepared**
3. Only a permanent with a prepare spell can become prepared, and not a second time while it is (723.3a): no second copy, no new one.
4. As it becomes prepared, its controller creates the copy in exile, at once and without the stack. The copy has only the prepare spell's characteristics; "except it's a 1/1 green Frog" on the permanent doesn't reach it (723.3c).
5. The copy stays while the permanent is on the battlefield and prepared, an exception to 704.5e. Losing all abilities, no longer being a creature, or becoming a copy of something else changes nothing: still prepared, same copy. When the permanent leaves, the copy ceases to exist at once; the card that comes back is a new object, not prepared (400.7).
6. The permanent's **current** controller may cast it, and nobody else, whoever owns the creature or prepared it.
7. It is an ordinary cast from exile: its mana cost, cost changes, its own timing (a sorcery only in your main phase with an empty stack), targets, "whenever you cast". It is not an alternative cost, so one may be applied to it.
8. The permanent stops being prepared as the spell becomes cast (601.2i), not before: a cast that is taken back leaves everything as it was. Countered or without a legal target: still not prepared, and the copy is gone (704.5e).
9. "Becomes unprepared" ends it too, and does nothing if it wasn't prepared (723.3b). No deck card does this; the event serves both.
10. A copy of the spell on the stack is a prepare spell too (723.3d) and unprepares nothing.

**Lorehold Archivist**
11. Upkeep trigger, **your** upkeep. Three or more cards in your graveyard that are an artifact, a creature or both; an artifact creature counts once. Counted as it would trigger and again on resolution (603.4). Tokens and copies are not cards.
12. Restore Relic: "your graveyard" is the caster's. The target is checked on resolution (608.2b). Then the card is exiled and the token made, under the caster's control.
13. The token copies what is printed on the card: nothing from its time on the battlefield, X is 0. It enters with what the card enters with, and "enters" abilities trigger. Not tapped, no haste, for good. A copy of a legendary permanent you control: the legend rule (704.5j).
14. A commander exiled this way: the token is made during the resolution, then its owner may put the card into the command zone (903.9a). A double-faced card: a token with both faces (707.8a). Another Archivist: a token with a prepare spell, not prepared.

## Design
- **The second definition: as for Adventures.** `Dsl.cs` parses `adventure` into its own definition `id + "::adventure"`. Do the same with `prepare` (`PrepareId`, `PrepareOf`): an instant or sorcery, any supported spell shape. Unlike an Adventure it gives no offer from the hand and no on-stack mark that changes where the card goes. A card may not have both.
- **The designation: a field of the permanent**, beside the Class level (`EngineClassLevels.cs`), left out when not set, new with a new object. It holds the id of the copy.
- **Two events.** "Prepared": the permanent, and the copy as a whole object (I3: the engine states the id, the definition and the creator). "Unprepared": the permanent. The applier makes or removes the copy with the mark (I4). When a prepared permanent leaves the battlefield, the applier of the zone change removes the copy with it, as `DropPermissions` does: one place, so no road off the battlefield can forget it. Casting unprepares in the applier of `SpellCastEvent`, or by its own event straight after it; choose one, and say which in the decision.
- **The copy is a `GameObject` in exile with `IsCopy`.** Until now `IsCopy` meant "on the stack only" (`Objects.cs`; `Events.cs` 1127 and 1430; `Engine.cs` 692, 707, 1316, 1865, 4575, 4911; `EngineLeftBehind.cs` 19; `PlayerApi.cs` 270). Read each. On the stack it is then what the engine knows already: it ceases to exist when it leaves. `ValidateState` gets the rule: a copy in exile if and only if one prepared permanent names it.
- **It isn't a card.** Look at everything that reads `State.Exile`: a count or a choice of exiled cards must not see it, nor "exile the top cards", hideaway or 903.9a.
- **The offer:** `PlayableOutsideHand` is the one answer behind offer and cast. Answer for a copy from the permanent's **derived** controller (I23), read each time, nothing granted (as `CastableFromTop` does). Then stealing needs no code.
- **Row 4.** **Probed on 0.3.80:** `controls` with a `card` selector in the graveyard passes the loader and then throws in play ("no behaviour ... loader should have rejected the card"). That is a fault today, though no supported card uses it. Either build it as this condition or refuse it by name and give the condition its own word; both ways every other `card` selector under `controls` must be refused. The words "artifact and/or creature" are `anyOf` or `anyTypes`; a permanent count with `anyOf` and `atLeast` already passes. `graveyardCount` (a cost's `per`) counts the same cards: share the counter. Ask for it at the trigger and on resolution, where `interveningIf` is asked now.
- **Row 5.** **Probed:** a spell can't exile a chosen card from a graveyard by itself yet (`moveZone` to `exile` is refused outside a mode), nor copy one (`copyPermanent` takes no such target). One whole shape with one target: exile, then a token copy. Use `MakeTokenCopy` with the copiable values of the **card's definition**, not of a permanent. It carries entry effects, the group and the triggers already; D104 (no copies of Auras) stays, and can matter only for a card that is an Aura and an artifact or creature.
- **Player API** (minor, additive): prepared on `PermanentView`, with the copy's id; the copy in exile marked as a copy with the name of its permanent. The offer is an ordinary `CastSpell`. No new question.
- **Text:** the creature's text, then the spell's name, cost, type and text; "becomes prepared" in the words of the card.

## Cases to test, beyond the checklist
| Case | Expected |
|---|---|
| 2, 3 and 4 fitting cards; one artifact creature among two others; three instants; three in an opponent's graveyard | no; yes; yes; yes (three cards); no; no |
| Three at the trigger, one exiled in response | trigger does nothing |
| Prepared, cast, next upkeep again | copy, no copy, a new one |
| Prepared at the next upkeep still | one copy, unchanged |
| It dies, is flickered, is bounced, with the copy waiting; its owner leaves the game | copy gone each time; the new object isn't prepared |
| Stolen while prepared | the thief may cast, on the thief's graveyard; the owner may not |
| All abilities lost; no longer a creature; becomes a copy of another creature | still castable |
| Helm of the Host copies it while prepared | token not prepared; can become so later, with its own copy |
| Cast with too little mana; in combat; with no target; a payment taken back | not offered or rejected; still prepared |
| Countered; the target gone in response | nothing made; not prepared |
| A cost reduction and a tax; a "whenever you cast" trigger; Strionic Resonator on the upkeep trigger | apply; triggers; no second copy |
| Restore Relic on: an artifact with an "enters" trigger, a creature with X, a legend you control, your commander, a double-faced card, another Archivist | rules 13 and 14, each |
| Restore Relic on **Summon: Yojimbo** (an enchantment creature card) | the token enters with one lore counter and chapter I triggers (715.3a; D118) |
| The Archivist's owner leaves while the spell is on the stack | what the engine does for any spell (800.4a) |
| Preview of the cast | changes nothing (I24) |

**Ablations,** each failing by name: the copy stays when the permanent leaves; the copy may be cast twice; the **owner** may cast it; the "if" isn't asked again on resolution; the token keeps a +1/+1 counter or copies the last state on the battlefield.
**Random games** (counted, never 0 over the 1,000): prepared, the copy cast, a copy removed unused, a token made by Restore Relic. The upkeep condition is slow to come true: give the card's games artifacts that sacrifice themselves, or cheap creatures (`ShapePartners`).

## No card lost, no slowdown
All supported cards against the engine before this slice, verdicts and texts. 25 games without the card: the same logs. Memory allocated is exact: compare it, as slice 10b did (limit 0.5%). No new walk over the battlefield: ask for prepared permanents only when the database has a prepare card (as `AnyCastFromTop`).

## Code map entries
`condition controls`, `trigger upkeep`, `effect copyPermanent`, `effect createToken`, `effect copySpell`, `effect castFromGraveyard`, `static castFromTop`. By name: `AdventureId`, `CastAdventure`, `PlayableOutsideHand`, `AddExilePlayOffers`, `DropPermissions`, `SpellCastEvent`, `IsCopy`, `MakeTokenCopy`, `DslVocabulary.Layouts`, `CastAffordable`. New code: `EnginePrepared.cs`. `docs/INVARIANTS.md`: whole; most at stake I3, I4, I5, I17, I21, I23, I24.

## Records
DSL: add to v0.49, still open. Next free after slice 11: engine 0.3.82, D119, O-86, PlayerApi 1.36.0. New open items: prepare spells with {X}, "becomes unprepared" as an effect, prepared by an attack or combat damage trigger if not built, choosing a card name (723.5).

## For the Builder project
- **Compiler:** layout `prepare` (its O-5), then the card; forms in `COMPILER_README.md` when merged. This makes 303 of 305, the finish line.
- **Play:** nothing breaks. A bot casts the copy as any spell; the page needs the copy shown beside its creature.

## Readings for the user
One, very rare and not a question now: you prepared the creature, someone else took it, and you leave the game while it stays. No rule says who owns the waiting copy. It stays, because the rule says it remains as long as the creature is there and prepared (723.3c).

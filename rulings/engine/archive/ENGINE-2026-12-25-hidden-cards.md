# Engine ruling: a hidden card you may see and play (Mystic Forge, Mosswort Bridge)

Date: 2026-12-25 · **Builder model: Opus. Reviewer model: Opus** (casting, what each player may see, the DSL schema). **This page is also the walkthrough:** no second one and no stop before code. It replaces `notes/play-from-exile-walkthrough.md` §7 and `notes/cast-while-resolving-walkthrough.md` §9, checked against the merged code of 0.3.75 (PR 52). Where the code contradicts it, stop and say so.
Advances: ROADMAP milestone 3, slice 7 of `notes/engine-order.md`. Tests, random games, process and report: `notes/engine-slice-checklist.md`.

**In plain terms:** two deck cards. Mystic Forge (Frodo) shows you the top card of your library and lets you cast it when it is an artifact or colourless. Mosswort Bridge (Vrondiss) hides one of four cards and lets you play it for free once your creatures have 10 power in all. What could go wrong: another player, or a bot, sees a card it must not see; or a card can be played at the wrong moment.

**One build session,** if it stays at these two cards. **General:** 33 legal cards let you look at the top card and cast or play some of them; 15 have hideaway.

## Order of work
| # | What | CR |
|---|---|---|
| 0 | `PLAYER_API.md` §4y: `PermanentView.Level` is **null** at level 1 (the page says 1) | |
| 1 | Who may see a card outside the public zones and their hand: one answer, read everywhere | 401.5, 406.3 |
| 2 | **Mystic Forge** whole | 401.5, 601.3 |
| 3 | Hideaway: exile one face down, the rest to the bottom at random | 702.75a, 406.3 |
| 4 | Playing the exiled card as the ability resolves; **Mosswort Bridge** whole | 607.2a, 406.3a, 608.2g, 305.2, 305.3 |

**Drop first: rows 3 and 4 together** (never one of them; hideaway stays refused by name). Rows 0 to 2 never drop. Not here: Lorehold Archivist (a card layout of its own).

## Magic rules (exact)
**Mystic Forge**
1. You see the top card at any time, also without priority; nobody else does. Not while a spell is being cast or an ability activated and the top card has changed: the new one shows when that is done (401.5; Wizards 2019-07-12).
2. You may cast it if it is an artifact spell **or** has no colours: normal timing, all costs, other ways to pay allowed (Wizards 2019-07-12). A coloured artifact is fine. Never a land, artifact lands included. Of a card with an Adventure, each half by its own characteristics.
3. The permission is asked for when the cast begins, not again: sacrificing the Forge for mana while casting changes nothing (601.3). "You": the controller of the Forge, and their library.
4. {T}, pay 1 life: exile the top card, face up; it can't be played. With an empty library the ability does nothing.

**Mosswort Bridge**
5. It enters tapped. Hideaway is a trigger, not part of entering: look at four (fewer if there are fewer), exile exactly one face down, the rest go to the bottom in a random order. One card in the library: that one is exiled. Not optional, nothing is revealed.
6. The player who looked may look at it for as long as it stays in exile, also when the Bridge is gone or stolen. So may everybody who has controlled the Bridge since (406.3; Wizards 2022-04-29). The others know only that a card is there and which Bridge it belongs to. It comes from the looker's own library, so its owner is always one who may look.
7. The last ability can be activated with any total power; it is counted once, on resolution: 10 or more, creatures you control then, negative power counted as it is.
8. Then you may play the card, right then or not at all; later you may activate again. A spell: no timing rule, no mana cost, additional costs and increases still paid, {X} is 0 (608.2g, 118.9). A land: only on your own turn and with a land play left; it uses that play (305.2b, 305.3).
9. The ability works on its own without the Bridge: destroyed in response, the card can still be played (607.2a, 113.7a). A Bridge that leaves and returns is a new object with a new card; the old one stays in exile for good.
10. Two cards exiled by one Bridge (the trigger was copied): "the card" is each of them (607.3). Refuse nothing: offer them one after the other.

## Design
- **Row 1.** `VisibleTo` (`PlayerApi.cs`) is the only question; today it says public zone or own hand. Make it answer for three things: the top card of one's own library with a Forge, a face-down card in exile, all else as today. Readers to change: `ViewFor` (exile is shown to all today, with a comment that no face-down card exists), `IsPublicObject` (a face-down card isn't), the refusal text in `SubmitDecision` that already asks `VisibleTo`, `NameFor` (`EngineOrderItems.cs`), `Redact` (`EnginePreview.cs`: keep the top card its player sees, hide a face-down one).
- **Row 2.** `SelfView` gets the top card, left out when not seen. `PlayableOutsideHand` is the one answer for offers and casts from outside the hand: let it also say yes for the top card of the player's library when a rule static of a permanent they control matches (spell, and each half of an Adventure; land never). `BeginCast` tests `State.Exile` before it asks: add the library's top. `AddExilePlayOffers` walks the permissions: add the top card beside it. No `PlayPermission` is granted: the static is read afresh each time. The static stands beside `castAsThoughFlash`, with `spells` as there; **probed:** `anyOf` with card types works, but there is no word for "no colours": add `colorless` to spell selectors. The last ability: **probed,** `exileTop` 1 without `play` and the cost {T}, 1 life pass today.
- **401.5** in row 2: the engine moves the card to the stack only when the cast commits, so the top card stays the one being cast until then. Not after it: when a cost pauses (an order question about a sacrifice), the card is on the stack and the view would show the next one. Give no top card while a payment is staged.
- **Row 3.** Don't put a mark on `GameObject`: every permanent would carry it (0.3.75 added one number and uses 0.3% more memory). `ExileLink` already ties a source to exiled ids: add who may look (one bit for each player) and that it is face down, both left out when unused. Every reader of `ExileLinks` today is about returning cards: check that a hideaway link never returns anything. The link ends when the card leaves exile, not when the Bridge does.
- **Who has controlled it since:** no event says that control changed (I23, it is derived). In the main loop, before anybody gets priority, and only while such a link exists: if the Bridge's controller isn't among those who may look, log one event that adds them (I3, I8).
- **The look** is `lookTop` with a new destination and exactly one card. `SubmitLibraryLook` logs `CardsRevealedEvent` for the card taken and takes 0 or 1: here no reveal, and 1. `RunLookRest` already does the random bottom. The request is seen by its player only, as today.
- **Row 4.** `FreeCastRequest` with its way back (`AskFreeCast`, `CancelFreeCast`), and `FreeCastOptions` reading the linked cards instead of the hand. A land is one more option: play it with `PlayLandTail`'s count, without its return to priority. **Probed:** `castFree` from exile is refused by name, and so is an `if` on an activated ability's effect: `compare` with `total` power exists for spells and triggers only. Judge "you may play the exiled card if ..." as one whole shape with a free number, not as an open `if`.
- **Taken back:** the card is face down again and the same players may look. So nothing is turned up before the cast commits; the request shows the card to its player, who may see it anyway.
- **Previews:** `lookTop` is already left out of sandboxes as hidden. A bot's preview must not learn a face-down card or an opponent's top card.
- **Player API** (minor, additive): the top card in `SelfView`; in exile, a face-down card without a name for those who may not look, with the permanent it belongs to; `FreeCastRequest` may offer a land.
- **Text:** as printed; hideaway with its number and no reminder text.

## Cases to test, beyond the checklist
| Case | Expected |
|---|---|
| The top card is an artifact, a coloured artifact, a colourless creature, a red creature, an artifact land; an Adventure whose halves differ | rule 2, each |
| The other players' views, refusals and previews with a Forge out, and with a hidden card | nothing that differs when that card is swapped for another (the non-interference test, extended) |
| A Forge stolen, gone, two of them; your library empty | seen by its controller only; by nobody; as one; no card, no crash |
| The cast from the top is taken back at each question; its cost pauses after the commit | the same card on top; no new top card until it is cast |
| A Forge sacrificed or tapped for the cast itself | rule 3 |
| Hideaway with 4, 1 and 0 cards | one exiled, the rest below; that one; nothing |
| The Bridge stolen, returned, destroyed with the ability on the stack | rule 6 and 9, each |
| 9 power, 10 power, 10 that becomes 9 in response | nothing; asked; nothing |
| The hidden card is a land: your turn with a play left, with none, another player's turn | played, and counted; not offered; not offered |
| It is a counterspell, a card with an {X}, one that needs a target and has none, one you decline | cast at a target on the stack; X = 0; not offered; stays, asked again next time |
| A player leaves: the Bridge's thief, the card's owner | the owner still sees it; the card is gone, no exception |

**Ablations,** each failing by name: everybody sees the top card; everybody sees the hidden one; the Forge casts any card; the power is counted on activation; a land from the Bridge is free of the land limit.
**Random games** (counted, never 0 over the 1,000): cast from the top, exiled by the Forge, hidden, cast from under a Bridge, a land played so. New cards must not take the only seed that covers an older case.

## No card lost, no slowdown
- All supported cards against 0.3.75, verdicts and texts, stamped as delivered and with the new version; the shape cards too.
- 25 games without these cards: the same logs, and memory allocated no more than 0.5% above 0.3.75 (`GC.GetTotalAllocatedBytes`). `VisibleTo` and the offers are asked all the time: ask first whether any card of the game has such a static (as `AnyExtraDice`) and whether any link is face down.

## Code map entries
`effect lookTop`, `effect castFree`, `effect exileTop`, `static castAsThoughFlash`. By name: `VisibleTo`, `ViewFor`, `Redact`, `NameFor`, `PlayableOutsideHand`, `AddExilePlayOffers`, `BeginCast`, `CastableNow`, `FreeCastOptions`, `AskFreeCast`, `SubmitLibraryLook`, `RunLookRest`, `PlayLandTail`, `ExileLink`, `SpellMatches`, `AbilityShapes`. `docs/INVARIANTS.md`: whole; most at stake I3, I8, I18, I23, I24. The face-down duty: `docs/ARCHITECTURE.md`.

## Records
The open DSL version (STATUS says which). DECISIONS, engine and PlayerApi: the next free numbers. New open items: playing lands from the top, "play with the top card revealed", face-down spells (morph from the top), the other hideaway conditions.

## For the Builder project
- **Compiler:** two cards, forms in `COMPILER_README.md` when merged.
- **Play:** the page shows the top card and one's own hidden card; a bot needs nothing to survive.

## Readings for the user
None. Every case has a rule number or a Wizards ruling.

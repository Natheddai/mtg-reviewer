# Engine ruling: playing cards from exile

Date: 2026-12-24 · **Builder model: Opus. Reviewer model: Opus** (casting, a choice as a permanent enters, new DSL shapes). **Walkthrough: written, `notes/play-from-exile-walkthrough.md`.** The builder writes no other; where the code contradicts it, stop and say so. **Both checked 2026-12-24 by a second Opus session against the CR, the Wizards rulings and the engine code, and corrected: go.**
Advances: ROADMAP milestone 3. Base read and probed: engine `943064d`, 0.3.58, DSL v0.41 (trial cards through `check-card`, the main ones repeated by the second reader; nothing was played). **Starts when E10, ward, modes, {X}, convoke and Auras are on `main`** (see Order).
Tests, random games, process and report: `notes/engine-slice-checklist.md`. Only what is special to this slice is below.

**In plain terms:** the engine learns "exile the top card of your library; you may play it this turn". That finishes three deck cards, and a fourth if there is room. What could go wrong: a card that stays playable too long or not long enough, or an exiled land that can't be played.

**Does it fit one builder session? Yes, by my estimate, for rows 1-3:** one permission store that exists already, one new effect, one entry choice of a kind that exists, one delayed trigger, no new kind of question. Eight unfinished deck cards play or cast something from an unusual place, but they are three different mechanics; four are out, see "Left out". What drops first:
1. **Mystic Forge.** Expect this one to drop. Don't start it unless it can be finished: half of it leaks a hidden card.
2. **Dragonhawk,** with its duration and its later trigger.

Rows 1 and 2 belong together and never drop.

## Cards
| # | Card (deck) | Passes today | To build | CR |
|---|---|---|---|---|
| 1 | Cori Mountain Monastery (D) | tapped unless you control one of two land types (in Clifftop Retreat); {T}: add {R}; {3}{R}, {T} with a draw instead | exile the top card; play it until the end of **your next turn** | 701.18b, 116.2a, 305.2, 514.2 |
| 2 | Outpost Siege (V) | the Dragons ability, alone | the Khans ability, until end of turn; "choose Khans or Dragons" as it enters, and only the chosen ability exists | 614.12c, 607.2d, 607.2m |
| 3 | Dragonhawk, Fate's Tempest (V) | "enters or attacks" as two triggers with a count of all your creatures; 2 damage to each opponent at every end step of yours | counting creatures **with power 4 or greater**; exile X cards; until your next end step; the later damage for cards still exiled | 500.4, 603.7a-c, 608.2h, 400.7 |
| 4 | **If room:** Mystic Forge (F) | {T}, pay 1 life, with a draw instead | the same exile without permission to play; look at your top card any time; cast artifact and colourless spells from there | 401.5, 601.3, 601.3e |

D = Dain, F = Frodo, V = Vrondiss. Build in this order: Dain +1, Vrondiss +2, and Frodo +1 with row 4.

**General rule, not per card.** By text search, about 310 legal cards exile from the top of your library and let you play or cast something; about 160 of them say plain "play" with one of the three durations below. Build:
- `exileTop`: a number or a computed amount, and an optional `play` with one of three durations: this turn, until the end of your next turn, until your next end step. Usable in activated, triggered and spell lists.
- "Choose A or B" as it enters, with any two words, and `ifChosen` on a **triggered** ability (14 legal cards print this form).
- "At the beginning of **your** next end step", carrying the cards this ability exiled.

**Refused by name for now:** "you may **cast**" only, a filter on what may be played, "without paying", "mana of any type", another player's library, exiled face down, "for as long as it remains exiled", "choose one of them", `ifChosen` on static and activated abilities, a word the card doesn't offer.

## Risky cases
- **All rows.** "Play" covers lands (701.18b): only in your main phase with an empty stack, and it uses a land play (305.2; rulings 2014-11-24, 2025-04-04). Spells keep their costs and timing. The permission belongs to the player, not to the source: it stays when the source leaves or changes controller (rulings: Armory Paladin 2024-03-08, Hugs 2024-07-26). The card is face up and everyone sees it. An unplayed card stays in exile for good (ruling: Showdown of the Skalds 2021-02-05). An empty library exiles nothing, and nobody loses for it (704.5b is about drawing).
- **An adventurer card** (Bofur and Glóin are in the same deck as Cori) may be cast from there as either half: 716.3d's last sentence; rulings 2022-06-10 (Gale's Redirection), 2020-04-17 (Lukka, Coppercoat Outcast). After the Adventure resolves it is a new exiled card with 716.3d's own permission: castable as the creature only, with no time limit.
- **A commander** exiled this way: its owner may move it to the command zone (704.6d). If it stays, it is cast from exile without commander tax, and that cast doesn't raise the tax (903.8).
- **Row 1:** a Plains entering at the same time doesn't count (ruling 2025-04-04, required test). Used on your own turn, it lasts through your **next** turn; used on an opponent's turn, through the turn you take next. An extra turn counts as your next turn.
- **Row 2 (rulings 2014-11-24, required tests):** one ability only, decided by the choice. A Siege that enters as a copy makes its own choice. A new controller keeps the old choice. Dragons has nothing to do with the creature type. The Siege and a creature leave together: Dragons still triggers (603.10a), also for each of several creatures.
- **Row 3 (rulings 2024-07-26, required tests):** X is counted once, on resolution, and Dragonhawk counts itself. Each ability counts only its own cards, so two attacks give two later triggers. Permission ends as your end step **begins**, before the damage trigger is on the stack (500.4), so nothing can be played in response. The damage counts cards still exiled as the trigger resolves. A card cast as an Adventure and exiled again is a new object and doesn't count (400.7). It is **one** hit of 2 for each card, not many hits of 2: ruling 2018-04-27 (Demonlord Belzenlok, same "for each" wording); test it with an effect that adds damage. No card left: no damage (120.8). Dragonhawk gone: it still deals the damage, as it last existed (608.2h, 113.7a). Known gap, older than this slice: for a source that left, the engine reads **printed** lifelink and deathtouch only (`DealAbilityDamage`; `LastKnownInfo` holds no keywords). Test with a made-up copy that has printed lifelink; name the gap in the report, don't fix it here. Resolving during your end step means the end step of **your next turn**, for the permission and for the damage (500.4, 513.2; ruling 2017-03-14, Aethermage's Touch); resolving on an opponent's turn means yours, not theirs.
- **Row 4 (rulings 2019-07-12, required tests):** only you see the card. An artifact land can't be played. You can't see the next card until the spell has been cast (401.5). For an Adventure, only that half's own type and colour count (601.3e, 716.3a). If the Forge is sacrificed for mana while you cast, the cast goes on (601.3 is checked at the start; ruling 2020-04-17, Lukka, Coppercoat Outcast). The real Forge has no such ability: test it with a made-up card that has the static and "sacrifice this: add mana".

`check-card` must drive it: a land and a spell on top, exiled and then played; Siege once per word; Dragonhawk through its end step with one card played and one left.
**Random games:** counted and never 0 over the 1,000: lands played from exile, spells cast from exile, permissions that ran out, each Siege word, Dragonhawk damage for two or more cards.

## Code map entries (`docs/CODE_MAP.md`)
`effect castFromGraveyard`, `effect lookTop`, `effect moveZone`, `effect damage`, `effect draw`, `trigger entersBattlefield`, `trigger attacks`, `trigger upkeep`, `trigger endStep`, `trigger leavesBattlefield`, `instead choose`; row 4: `static castAsThoughFlash`, `cost payLife`.
Not in the map, search the name: `PlayPermission`, `ValidatePlayLand`, `BeginCast`, `EmitPriorityRequest`, `GoToStep`, `ApplyPlayerGone`, `ExileLink`, `ExiledByPreviousEffect`, `DelayedTrigger`, `FireDueDelayed`, `EffectiveTriggers`, `ChosenType`, `ChooseOptions`, `ReadsHiddenOrRandom`, `DetectZoneTriggers`, `LastKnownFromLog`, `ApplyPermissionEnded`; row 4: `ViewFor`, `VisibleTo`, `Redact`. New code goes in `EnginePlayFromExile.cs`.

## Records
- DSL: the open version. Next free engine version and DECISIONS ID. PlayerApi: next minor.
- INTERPRETATIONS: the Belzenlok and Aethermage's Touch rulings above, applied to Dragonhawk.
- For Play's next re-pin: `PlayLand`, `CastSpell` and `CastAdventure` can name a card in **exile**, so a bot or the screen must not look it up in the hand only; one new kind of entry choice (Khans or Dragons); exiled cards show who may play them and until when.

## Order
**E10, ward, modes, {X}, convoke, Auras, then this slice.** One engine slice at a time.
| Slice | What this one needs from it |
|---|---|
| Convoke | nothing. A card played from exile can be paid for with creatures as usual |
| E10, ward | nothing. The Dragons ability targets, so ward triggers on it as on any other |
| Auras | nothing, but both add a kind to `EntryChoiceRequest` (`enchant` there, `word` here). An Aura card exiled here is cast from exile like any other spell: one test |
| Modes | goes first: it changes the first checks of a cast, and its flashback (its row 6, may have been left out) adds another reason to cast from outside the hand. If it is there, extend it |
| {X} | goes first: same casting steps. A card played from exile asks for X as usual. See if its "times N" amount can be reused for "2 for each card" |

Nothing here waits on Auras, so the two can swap: both finish three deck cards, but Auras also completes cards that already count as working.

## Left out, and where it should go
- **Buster Sword (F, S), Rishkar's Expertise (V), Mosswort Bridge (V):** these cast or play a card **while an ability is resolving** (608.2g), free and ignoring timing. The engine has to run a whole cast inside a half-finished ability, which is a pause-and-resume change with its own ruling and walkthrough. **Agreed at the check: a slice of its own, after the ones already planned:** three cards, four deck lines. Mosswort Bridge last, because it also needs face-down exiled cards (406.3), which the engine doesn't have.
- **Leonardo, Sewer Samurai (S):** three mechanics for one card: sneak (702.190), finality counters (122.1h) and casting from the graveyard by a static ability. Put it with the last cards. Row 4's static would do part of it.

## Readings for the user
None. Each case above has a rule number or a Wizards ruling.

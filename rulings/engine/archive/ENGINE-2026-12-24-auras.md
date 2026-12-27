# Engine ruling: Auras

Date: 2026-12-24 · **Builder model: Opus. Reviewer model: Opus** (casting, pause and resume, new DSL shapes). **Walkthrough: written, `notes/aura-walkthrough.md`.** It updates the one reviewed on 2026-11-20 (engine `docs/walkthroughs/2026-11-20-auras-enchantment.md`) and wins where they differ. The builder writes no other; where the code contradicts it, stop and say so. **Both checked 2026-12-24 by a second Opus session against the CR, the Wizards rulings and the engine code, and corrected: go.**
Advances: ROADMAP milestone 3 (R-3; engine O-10, O-1). Base read and probed: engine `943064d`, 0.3.58, DSL v0.41. **E10, ward, modes, {X} and convoke are on `main` now (0.3.63); updated for them 2026-12-24:** step 0, the DSL version, step 3, Records, Order and walkthrough §0.
Tests, random games, process and report: `notes/engine-slice-checklist.md`. Only what is special to this slice is below.

**In plain terms:** the engine learns to cast an enchantment onto a creature or land, keep it there, and put it in the graveyard when what it enchants is gone. That finishes three Frodo cards and opens the way for about 1,190 legal Auras. What could go wrong: an Aura left lying on the battlefield with nothing to enchant, or one that comes back without its owner being asked where it goes.

**Size, honestly:** only **three** deck cards are Auras. It is a small slice with one new mechanic; a fourth card is there if there is room. Nine cards that already count as working only do all they say once Auras exist (step 4).

## What changed since 2026-11-20
The old plan refused every effect that puts an Aura onto the battlefield without casting it. **That no longer holds.** Banishing Light (Frodo) can exile an opponent's Aura and give it back, and three made-up cards that would do it also pass today: returning an enchantment card from the graveyard, searching for an Aura onto the battlefield, and "goes to the battlefield instead of the graveyard". So this slice builds the owner's choice (303.4f-g). It is cheap: the engine already asks "as this enters" questions. Played for this ruling: a card coming back from Banishing Light was asked for its creature type, by its owner, while still in exile.

## Cards
| # | Card (deck) | Passes today | To build | CR |
|---|---|---|---|---|
| 1 | Ethereal Armor (F) | the bonus and first strike, on an Equipment | Auras | 303.4, 702.5a, 608.3c, 704.5m |
| 2 | All That Glitters (F) | the same bonus counting one card type | a count of "artifact and/or enchantment" | 613.4c |
| 3 | Ossification (F) | exile until it leaves, for a target creature | enchant basic land you control; target creature **or planeswalker** | 205.4c, 303.4c, 610.3 |
| 4 | **If room:** Konda's Banner (S) | a plain bonus and equip | "can be attached only to a legendary creature"; a bonus for creatures sharing a colour, and one for sharing a creature type, with the equipped creature | 301.5b-c, 704.5n, 613.4c |

F = Frodo, S = Slow Samurai. "Passes" means `check-card` accepted a trial card; the bonuses weren't played.

## Build, in this order
0. **Two small faults from the convoke review** (`ENGINE-2026-12-24-c495a70-review.md`), before any card. Tests to paste: `notes/convoke-review-probes.cs.txt`; two of them fail today, the rest hold code that no test held.
   - **A cast that can no longer be paid must be taken back, not throw.** A counted source ("{T}: add {G} for each creature you control") chosen with a creature that is sacrificed for mana first makes less than the answer was checked with. `CastStillPayable` calls that an engine bug unless a player has ever left. Take the cast back when a chosen source made less mana than it was chosen for, or a player left **during this payment**; anything else still throws. The same check for activations (`EngineActivated.cs`), attack costs and payments on resolution, which throw too: an activation is taken back, the attack is declared again, a payment on resolution counts as not paid. 601.2h, 734.1.
   - **`OtherSubtypes`** (`EngineConvoke.cs`) lacks Book, Communicator, Heartwood, Vibranium and Plan (205.3g-h). Better: ask whether a subtype is in the CR's own list of creature types (205.3m), which `docs/cr/cr-205.3-subtypes-20261106.json` has by kind, through the generator (`tools/gen-subtype-table.py`), so that a new CR can't leave them behind again.
1. **Auras** (walkthrough §1-4), general: `enchant` takes a selector for any permanent, so "creature", "creature you control", "land", "artifact or creature" and "nonland permanent" are one mechanic. DSL in the open v0.43 unless it was handed off (STATUS says so).
2. **An Aura that enters without being cast** (§5). Same pull request, not optional.
3. **Cards 1-3.** `anyTypes` becomes legal in a count, for every count. "Creature or planeswalker" needs two things, both probed on 0.3.58: `Planeswalker` isn't in the list of `anyTypes` (still so on 0.3.63; `types` has it, and {X}'s Magmaquake got an `anyOf` wording of its own), and an exile-until target with `anyTypes` is refused even for "artifact or creature". The planeswalker half matches nothing yet and doesn't count as tested.
4. **Cards that were waiting for Auras,** one test each with a real Aura: Open the Armory finds one, Sigarda's Aid casts one at instant speed, Thran Power Suit counts one, Koll, Reyav and Warchanter Skald see "enchanted", Sram draws, Norika casts one from the graveyard, Banishing Light (below).
5. Card 4, if there is room.

**Refused by name for now:** enchant player or opponent (50 card faces) and enchant a card in a graveyard (3); an Aura that is also a creature (bestow, 303.4d); two enchant abilities on one card (no legal card has them); an Aura token, a token copy of an Aura, or a copied Aura spell, which would become a token (608.3f; no deck card copies one); a type-changing bonus on an Aura that can enchant something other than a creature (walkthrough §6); "this effect doesn't remove this Aura" (702.16n).

**Does it fit one builder session? Yes, by my estimate, without card 4:** one mechanic, no new kind of question, no layer edits; most of the work is tests. If it runs short, drop in this order:
1. **Konda's Banner.** Expect this one to drop.
2. **Ossification.** It goes to the next slice with its target shape and its land tests; `enchant` stays general.

Ethereal Armor, All That Glitters and step 2 never drop: once one Aura loads, Banishing Light can give it back, and without step 2 that goes wrong. Step 4's Banishing Light tests stay with step 2.

## Required tests
| Case | Expected | Source |
|---|---|---|
| Ethereal Armor alone on a 2/2 | 3/3 with first strike: it counts itself | ruling 2021-03-19 |
| Your Armor on an opponent's creature | counts **your** enchantments, also your Auras on their permanents | rulings 2021-03-19, 2019-10-04 |
| The enchanted creature changes controller | the Aura stays, still yours, still counts yours | 303.4e |
| All That Glitters with an artifact enchantment | counted once | ruling 2019-10-04 |
| The target is gone or illegal on resolution | graveyard, never on the battlefield, nothing triggers | 608.3b; ruling 2018-03-16 (Rancor) |
| Opponent's hexproof creature; shroud; protection from the Aura's colour | not a legal target | 702.11b, 702.18a, 702.16b |
| The creature dies | the Aura follows at the next check. Two creatures at once, both enchanted | 704.5m, 704.3 |
| Feat of Resistance or Brave the Elements naming white, on a creature with your white Aura | the Aura goes to the graveyard, Equipment of another colour stays | 702.16c |
| Ossification's land is destroyed, stops being yours, or isn't basic | Ossification to the graveyard, then the exiled card returns | 303.4c, 610.3; ruling 2013-09-15 (Chained to the Rocks), see "How to test" |
| "Enchant creature you control": the Aura **or** the creature changes controller | the Aura goes to the graveyard; if both go to the same player, it stays | 303.4c, 109.5; ruling 2017-04-18 (the Cartouches) |
| Ossification gone before its trigger resolves; it exiles a token | nothing exiled; the token never returns | rulings 2023-02-04 |
| Ossification exiles an enchanted and equipped creature | Auras to the graveyard, Equipment stays | ruling 2023-02-04 |
| **Banishing Light gives an Aura back** | its owner chooses, no target: an opponent's hexproof creature is allowed | 303.4f; ruling 2025-07-25 (Banishing Light) |
| Nothing it can enchant | stays in exile for good, its link gone; from the graveyard or library: stays there | 303.4g; same ruling |
| Only a bad choice is left (an opponent's creature) | it must still be chosen | ruling 2020-08-07 (Open the Vaults) |
| An Aura and a creature return in one event, also from two Banishing Lights that left together; both orders | the Aura can't go on that creature | 610.3d, 303.4f; rulings 2020-11-10 (Triumphant Reckoning), 2020-08-07 (Open the Vaults) |
| Two Auras return in one event | neither sees what the other gives | ruling 2007-02-01 (Retether) |
| Auras of two owners return in one event | asked in turn order from the active player | 101.4; ruling 2020-08-07 (Open the Vaults) |
| Banishing Light gives Ossification back | it needs a basic land of its owner; its trigger happens again, with a new target | 303.4f, 603.6a |
| The chooser, or the owner of a listed creature, leaves while being asked | walkthrough §5 | 800.4a |
| Ward, once it is a trigger | an Aura spell triggers it; an Aura put there without casting doesn't | 702.21a, 115.1b |

**How to test Ossification's land.** Probed: nothing in the engine takes control of a land or makes it nonbasic. Play "the land is destroyed" whole. Show "stops being yours" with a made-up "enchant creature you control" Aura and a `gainControl` ability, and "isn't basic" as an illegal target on casting. Test the legality check itself for both on a prepared state, and say in the report that these two weren't played with Ossification.

616.1, both orders: an Aura spell entering under two replacements; an Aura coming back under two.
Card 4: equip may target any creature you control, and on a nonlegendary one the Banner stays where it was, the cost paid; it falls off when the equipped creature stops being legendary (301.5b, 704.5n; rulings 2020-08-07 O-Naginata, 2015-02-25 Gate Smasher, same wording). A creature gets at most +2/+2, the equipped one included; opponents' creatures too; a colourless creature shares no colour (rulings 2004-12-01).

**Random games:** the three cards join the rotation, with creatures and basic lands beside them, and an Aura beside the Banishing Light shape. Count Auras that entered attached, 704.5m, and Auras asked for on return; none may be 0 over the 1,000 games. `ValidateState`: whenever a player has priority, every Aura on the battlefield enchants something legal.

## Code map entries
`keyword enchant`, `keyword equip`, `effect attach`, `effect unattach`, `static modifyPT`, `static grantKeyword`, `static castAsThoughFlash`, `effect castFromGraveyard`, `effect moveZone`, `effect search`, `replaces entersBattlefield`, `instead choose`, `instead moveZone`. Not in the map, search the name: `LegalEquipHost`, `IllegalAttachments` (EngineAttach.cs); `HostOf` (Effects.cs); `LinkedReturnStep`, `ExileUntil` (EngineZoneReturns.cs); `SpellTargetSelector`, `LegalTargetOptions`, `ValidateTarget`, `RebuildProposed`, `StageEntryAsk`, `BeforeBatch`, `ContinueMoves` (Engine.cs); `MoveResume` (ReplacementOrder.cs); `EntryPass`, `ApplyRemainingSelfEntries` (Effects.cs); `UnimplementedSubtypes`, `ExileUntilTargetFields` (DslV06Tables.cs); `AbilityAsSpell` (EngineActivated.cs), `ReturnIntents` (EngineZoneReturns.cs), `EntryKind` (EnginePreview.cs). New code goes in `EngineAura.cs`.
`docs/INVARIANTS.md`: read it whole, this is a commit-path slice. Most at stake: I4, I5, I6, I15, I18, I20 (its text changes), I21, I23.

## Records
- Next free: DECISIONS D98, engine 0.3.64, PlayerApi 1.20.0.
- DECISIONS: a new entry; D24 (host chosen before the 616.1 order) is retired, because the choice now comes after it. O-47 and D84 (when a linked return runs) stay. Close O-10 and O-1; O-21 loses its Aura half; O-47 stays (tokens).
- `PLAYER_API.md`: `EntryChoiceRequest` gets the kind `enchant`; its options are permanents. Next minor. For Play's next re-pin: bots must answer it, and should put a helpful Aura on their own creature, not on an opponent's.
- For the compiler: `enchant` with its selector; a count with `anyTypes`.

## Order
**E10, ward, modes, {X}, convoke, then Auras, then play from exile.** One engine slice at a time. (Convoke before Auras: decided 2026-12-24, reasons in `ENGINE-2026-12-24-convoke.md`; Auras needs nothing from it.)
| Slice | What Auras need from it |
|---|---|
| E10 | nothing it can't do without; it may bring "creature or planeswalker" as a target |
| Ward | **must come first:** an Aura is a targeted spell, and today's surcharge would have to be built in and taken out again |
| Convoke | nothing. For card 4, `CreatureTypes` (`EngineConvoke.cs`) already says which subtypes are creature types |
| Modes, {X} | nothing. Both change the same casting steps, so not beside them. They go first only because they finish more cards (6 and 8 against 3); Auras can move up to any place after ward |

## The three readings: all settled, nothing is open for the user
The first draft listed these for the user. Each has an official Wizards ruling on a card that works the same way (level 2), and the CR says the same. Build them and cite the source in the test; no `INTERPRETATIONS.md` entry is needed.
1. **An opponent takes control of the land Ossification is on, or it stops being basic:** Ossification goes to the graveyard and the exiled card returns under its owner's control. CR 303.4c, 109.5, 704.5m, 610.3c. Chained to the Rocks ("Enchant Mountain you control", the same exile), 2013-09-15: "If the land Chained to the Rocks is enchanting stops being a Mountain or another player gains control of it, Chained to the Rocks will be put into its owner's graveyard when state-based actions are performed."
2. **Two Banishing Lights leave at the same moment, one holding an Aura, one a creature:** both cards return at the same moment (610.3d), so the Aura can't go on that creature. Triumphant Reckoning, 2020-11-10: "An Aura returning to the battlefield this way can't be attached to anything else entering the battlefield at the same time. If it enchants a permanent, you have to choose one already on the battlefield." If the Lights leave one after the other, the first card is back already and can be chosen.
3. **Equip for Konda's Banner with a nonlegendary target:** allowed; the Banner doesn't move. CR 702.6a, 301.5b, 701.3b. O-Naginata ("can be attached only to a creature with 3 or greater power"), 2020-08-07: "O-Naginata's equip ability can target any creature you control—but if the creature's power is 2 or less, it won't become attached as it resolves." Gate Smasher, 2015-02-25, says the same.

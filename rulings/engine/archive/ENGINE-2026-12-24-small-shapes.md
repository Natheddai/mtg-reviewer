# Engine ruling: small separate shapes, in two slices

Date: 2026-12-24 · **Builder model: Opus. Reviewer model: Opus** (attack legality, layers, replacement on entry, a new kind of question). **This page is also the walkthrough:** "Design" below; no second one and no stop before code. Where the code contradicts it, stop and say so.
Advances: ROADMAP milestone 3. Read at engine 0.3.69, and slice A again at 0.3.70 (PR 47, DSL v0.45): it still fits, with the two additions marked 0.3.70. **Both slices are merged: A (PR 48, 0.3.71), B (PR 49, 0.3.72). Druid of Purification (row 4 of B, rule 16) wasn't built and is now in slice 2 of `ENGINE-2026-12-24-planeswalkers.md`.** Tests, random games, process and report: `notes/engine-slice-checklist.md`. Order by the user (12-24): after token copies, before planeswalkers.

**In plain terms:** seven cards that each need one or two small new rules. The first slice finishes three Dain cards that act in combat, the second up to four: two or three Vrondiss cards and one Slow Samurai. What could go wrong: an attack that is refused although it is legal, or a creature that is "every creature type" and slows every game down.
**Why two:** slices have finished two to four cards each. Each card stands alone; one that doesn't fit is dropped whole.
Texts: `relay/engine-card-data-20261127/cards.jsonl`. Rulings: `python3 tools/card_rulings.py "<card>"`.

## Slice A: combat (three deck lines, all Dain)
| # | Card | Exists | New |
|---|---|---|---|
| 1 | **Dáin Ironfoot** | the Axe token with its own abilities (probed) | "when you do, attach it to target creature you control", for the token just made; a keyword for "each equipped attacking creature" |
| 2 | **Dwarven Vigilantes** | "you may … if you do"; damage equal to its power | a trigger "attacks and isn't blocked"; "assigns no combat damage this turn" |
| 3 | **Glóin, Dwarf Emissary** | sacrificing a Treasure as a cost; "once each turn" on an entry trigger (`v06.triggerLimit`) | a historic spell as a cast trigger; "once each turn" there too; goad |

**Drop first:** row 3, whole. It then goes to the slice with Crown of Gondor and Leonardo, which also turns on who attacks whom. Goad is the largest piece here: no rule in the engine makes a creature attack today.

## Slice B: types and entering (three deck lines, a fourth if there is room)
| # | Card (deck) | Exists | New |
|---|---|---|---|
| 1 | **Taurean Mauler** (V) | its counter trigger (probed) | changeling |
| 2 | **Rhythm of the Wild** (V) | haste with no end; counters on entry | "can't be countered" as a static; riot, given to others |
| 3 | **Sensei Golden-Tail** (S) | bushido 1; named counters | an activated ability that puts a named counter on a target, and gives that creature bushido 1 and a creature type with no end |
| 4 | **Druid of Purification** (V), only if there is room | destroying a group together | each player in turn may choose a permanent |

**Drop first:** row 4. It then goes to the slice with Crown of Gondor and Leonardo.

## Magic rules (exact)
**Dáin**
1. The second part is a reflexive trigger (603.12): it triggers only if the Axe was made, and its target is chosen then, any creature you control. "It" is that Axe: gone by then, nothing moves. An illegal target: the Axe stays unattached.
2. "Each equipped attacking creature": anybody's, with at least one Equipment on it (an Aura doesn't count), as the ability resolves. Those creatures keep double strike this turn if they lose the Equipment; later ones don't get it (611.2c).

**Dwarven Vigilantes**
3. It triggers once, as blockers are declared, if no creature is declared as a blocker for it, also when it entered attacking (509.3g; Wizards 2013-04-15). It doesn't trigger if it was blocked and the blocker then left.
4. The target is chosen as the trigger goes on the stack; the "may" is answered as it resolves. The damage is its power then, or as it last existed if it has left (608.2h). Target illegal: the ability doesn't resolve, and it deals its combat damage as usual.
5. After a yes it assigns none in any combat this turn (510.1a), also with first or double strike and trample. That is not prevention: there is no damage event at all.

**Glóin**
6. Historic: legendary, artifact or Saga; two of them count once (700.6). Cast only, so never a land. The Treasure is made before the spell resolves, even if that is countered (Wizards 2023-06-16).
7. **Goad** (701.15): a mark on the permanent, not an ability and never copied. It lasts until the next turn of the player who goaded, also after a change of controller or a loss of abilities. The same player again: nothing new. Each other player who goads adds a mark.
8. A goaded creature carries these requirements at each declaration (508.1d): it attacks if able, and, for each player who goaded it, it attacks a player other than that one if able. A declaration is legal when it obeys as many requirements as any legal declaration could.
9. Nobody has to pay: a player it could attack only at a cost doesn't count as "able" (508.1d). Tapped, summoning sick, "can't attack": it stays home. With only the goading player left to attack, it must attack them.

**Taurean Mauler**
10. Changeling is a characteristic-defining ability: every creature type, in every zone (702.73a, 604.3). It is read first in layer 4 (613.3), so "becomes a Samurai" that replaces types still replaces them, and losing all abilities (layer 6) leaves the types.
11. Creature types only: never Equipment, Aura or a land type.

**Rhythm of the Wild**
12. A creature spell of yours can still be the target of a counterspell; it isn't countered, and the rest of that spell or ability happens (Wizards 2019-01-25). The same for ward: they may be asked to pay, and nothing is countered.
13. Riot (702.136a) replaces how the creature enters: its controller chooses a +1/+1 counter or haste, and nobody can act before that. Two Rhythms: two choices (702.136b). Nontoken creatures only, looked at as they would enter (614.12). The haste has no end, stays when Rhythm leaves and isn't copied.
14. Beside "enters tapped", Banner-like counts or another riot: ordinary 616.1 order.

**Sensei**
15. The counter is only a marker: taking it away changes nothing (Wizards 2004-12-01). Samurai is added to the other types (205.1b). Each use gives one more bushido 1, and each triggers separately (702.45b).

**Druid**
16. In turn order from you, each player **may** choose an artifact or enchantment that **you**, the Druid's controller, don't control. The choices are open, and two players may choose the same (101.4b; Wizards 2021-07-23). Not targets: hexproof, shroud and ward say nothing. Then all of them are destroyed together.

## Design (the walkthrough)
- **When you do (1):** `reflexive` exists after a payment and after an attach (`v06.whenPaid`, `v06.attachThenReflexive`). Add "after a token was made", which carries the token's id; hand the ability over in `QueueTrigger`, or the ordering question names it badly (0.3.68).
- **A group with a keyword (2):** the group is locked as it resolves, as `spellGroups` does. `attachedBy` and `state: attacking` both exist as selector fields; what is missing is the two together in a triggered `grantKeyword`.
- **Not blocked (3):** one more event where `blocks` and `becomesBlocked` are found (`EngineWatchers.cs`), from the committed declaration. A turn in which the defender has no creatures still declares no blocks: it triggers then too. **0.3.70:** that empty declaration is logged at a second place, in the loop over defenders (`Engine.cs`), which looks for no triggers, and `DetectBlockTriggers` returns at once when nobody blocks. Both must find the new event. Commit `9d22689` (`beginningOfCombat`) shows each table that has to name a new event.
- **Assigns nothing (5):** a mark on the object until end of turn, read where attackers and blockers assign (`Engine.cs`, 510.1). The combat preview must read it too.
- **Goad (7-9):** the marks live on the permanent (who, until when). One function gives, for a creature, the players it may attack for free and the most requirements it can obey; the check of a declaration and the request read the same function. Creatures don't limit each other today, so the best is found creature by creature; leave one place where "no more than one creature can attack" (The Eternal Wanderer, later) can join in. `DeclareAttackersRequest` says for each creature what it must do (a new optional field; tell Play: a bot that ignores it gets a refusal). The bots' and the tests' default declarations must obey it.
- **Changeling (10):** a mark on the derived types ("every creature type"), answered where a selector asks for a subtype. **Don't put 300 words in a list:** the derived types are read for every creature in every check. These readers must know the mark: selectors in all zones (search, hand, graveyard, spells), `CreatureTypes` (`EngineBatch7b.cs`, which Konda's Banner uses: a changeling host shares with every creature that has a type), the "shares a type with your commander" check of Path of Ancestry, chosen types, and the names of cards' groups in convoke and in counts. A test names each reader.
- **Can't be countered (12):** a rule static on spells, asked where each way of countering ends. **0.3.71:** those are two places, `RunCounterStackItem` (`EngineWard.cs`: ward; its comment waits for this) and `case CardEffect.CounterTargetSpell` in `Engine.cs` (a counterspell resolves; the counterspell itself still resolves and goes to the graveyard). Both end in `MoveSpellToGraveyardOrCeasePausable(..., "countered")`: one shared question before both. A spell copy can't be countered either (it is a creature spell you control).
- **Riot (13):** an entry replacement that comes from **another** permanent, like "artifacts enter tapped"; the choice is an `EntryChoiceRequest` with a new kind, staged like the others. As a printed keyword it is the same thing with itself as the source: load that too.
- **Sensei (15):** two layer entries on the target, `indefinite`, origin `resolution`; bushido given as an ability, so that "for each point of bushido it has" counts it.
- **Druid (16):** `ChooseObjectsRequest` for each player in turn, none allowed, kept in the staged state until the last answer. A player who leaves is skipped; what they chose already stays chosen.

## Cases to test, beyond the checklist
| Case | Expected |
|---|---|
| Dáin enters with no other creature | he can carry the Axe himself |
| Vigilantes unblocked with an extra combat afterwards; target gone in response | no combat damage in both; ordinary combat damage |
| Three players; the creature goaded by one; by both; by the only player it can attack | attacks the other; either; that one |
| Goaded by A; attacking B costs mana (Ghostly Prison) | it must attack; A for free, or B if its controller pays |
| The goaded creature changes hands | the new controller must attack with it |
| **0.3.70:** Helm of the Host on Dáin; on a goaded creature; on Vigilantes that assign no damage this turn | the token makes its own Axe and attaches that one; the token isn't goaded; it deals its combat damage (707.2) |
| Mauler: Path of Ancestry, Konda's Banner on it, a chosen type, "Dwarf or Dragon card" in a search, all abilities lost | counts everywhere; still every type |
| Rhythm with a creature that enters as a copy, enters tapped, or comes back from exile; two Rhythms; a token | asked each time; asked twice; not asked |
| **0.3.71:** riot with haste on a goaded creature, in the turn it came in; a goaded creature becomes a Samurai | it must attack (508.1d); the goad stays |
| Ablations | the reflexive trigger without a token; the goad marks not read; the mark for every type not read in a library; riot after entering: each fails, named |

**Speed:** 25 random games on one machine, both builds, three times in turns: at most 5% more time (slice B above all).
**Trap:** a new target word changes how older cards are read (left-over ruling, "What the ways to pay left").

## For planeswalkers, later
Goad says "a player": a goaded creature that can attack another player obeys nothing more by attacking a planeswalker (701.15b; Wizards 2023-06-16). If row A3 is built first, the planeswalker slice adds that case.

## Records
DSL v0.46 is open (0.3.71 began it) unless STATUS says the compiler took it (then v0.47); look again just before the push. DECISIONS, engine and PlayerApi: the next free numbers.

## Readings for the user
None. Each case has a rule number or a Wizards ruling.

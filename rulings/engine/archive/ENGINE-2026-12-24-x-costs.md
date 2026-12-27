# Engine ruling — {X} costs, and the amounts the last {X} deck cards need

Date: 2026-12-24 · **Builder model: Opus. Reviewer model: Opus** (casting, a new decision type, new DSL shapes). **Walkthrough: yes, already written:** `ENGINE-2026-12-24-x-costs-walkthrough.md` beside this file. The builder doesn't write a second one; where the code contradicts it, stop and say so. **Both checked 2026-12-24 by a second Opus session against the CR, the Wizards rulings and the engine code, and corrected: go.**
Advances: ROADMAP milestone 3. **Base read and probed:** engine `943064d`, 0.3.58, DSL v0.41 (60 trial cards through `check-card`; the second reader played one, see row 5). **E10, ward and modes are on `main` now (0.3.61); updated for them 2026-12-24:** the versions, the table at the end, and walkthrough §0.
Tests, random games, process and report: `notes/engine-slice-checklist.md`. Only what is special to this slice is below.

**In plain terms:** the engine learns to ask "how much is X?" when a spell is cast or an ability is used, and to remember the answer. That opens 536 legal cards with {X} in their mana cost (first writer's count), and here four deck cards, all for Vrondiss, or up to eight if there is room. What could go wrong: X is forgotten on the way (a copy, a pause), or the player is offered an X they can't pay.

**Size: one builder session does not hold all eight.** E9a needed several sessions for such a list, and the modes slice was cut to four cards for the same reason. So:
- **The slice:** rows 1, 2, 3, 4. They carry the whole {X} question, X in copies and pauses, and the bigger library look.
- **If room, in this order:** row 5, row 8, row 7, row 6. Start one only if it can be finished. **Row 6 drops out first,** then 7, 8, 5: row 6 needs the most that nothing else here uses (X counters as a cost, mana for abilities of Dragons), row 8 the least (row 4's look, ward's payment).
- What is left becomes its own short slice from this same ruling and walkthrough; no new plan.

**State 2026-12-24: rows 1-4 are merged (engine 0.3.62, D96; `ENGINE-2026-12-24-3952d10-review.md`). Rows 5, 8, 7 and 6 (Klauth, Depala, Kentaro, Crucible of the Spirit Dragon) are not built; the Builder project decides when they come.** What that slice finds:
- The amount `x`, `ChooseXRequest`, X on spells, abilities and copies are there. `ChooseXRequest` is answered only for a cast or an activation (`SubmitX`): row 8 adds the payment as something resolves.
- `addMana` doesn't take the amount `x` yet (refused by name). Row 6 needs it, row 5 the total power, both the mix of colours.
- Reveal and choose takes one card for each filter; `all` (row 8) isn't built.
- `SpellTotal` still knows only `free`: row 7 builds the base cost of the chosen way.

## Cards
| # | Card (deck) | Passes today | To build | CR |
|---|---|---|---|---|
| 1 | Magmaquake (V) | damage to each creature without flying, fixed or counted | {X} in a mana cost; X as an amount; "and each planeswalker" (see below) | 107.3a, 601.2b, 120.8 |
| 2 | Tyvar's Stand (V) | the whole card with a counted amount in place of X | X as power and toughness | 107.3a, 608.2b |
| 3 | **Klauth's Will (V): this slice finishes it** | the first mode's damage, as a whole spell | "up to X target artifacts and/or enchantments"; the modes themselves come from the modes slice | 700.2d, 601.2b-c, 115.6 |
| 4 | Green Sun's Twilight (V) | a triggered look at a fixed number of cards, one taken | the look in a spell, revealed to everyone, X plus one cards; one creature and/or one land; if X is 5 or more, hand or battlefield | 701.20a, 609.3, 305.4, 110.2a |
| 5 | Klauth, Unrivaled Ancient (V) | the total power of attackers as a draw count. **Not the mana:** a fixed-amount attack trigger passes `check-card`, but played on `943064d` it adds no mana; and "only to cast spells" on a trigger is dropped without a refusal | the restriction on a trigger's mana; that amount for mana; any combination of colours. Mana from an attack trigger, and mana that stays until end of turn, come from E10 row 1 | 605.1b, 608.2h, 106.6, 500.5 |
| 6 | Crucible of the Spirit Dragon (V) | removing two storage counters for {R}{R}; putting one there comes from E10 row 2 | X counters as a cost; any combination of colours; mana for abilities of Dragons | 107.3a, 602.2b, 605.1a, 106.6 |
| 7 | Kentaro, the Smiling Cat (S) | bushido | generic mana equal to its mana value instead of a Samurai spell's mana cost | 118.9a, c-d, 202.3 |
| 8 | Depala, Pilot Exemplar (D) | both bonuses, each alone; the "becomes tapped" trigger with "pay {2}, if you do", taking one card | "pay {X}" with X chosen as it resolves; X cards; taking all Dwarves and Vehicles | 107.3f, 118.12, 608.2g |

V = Vrondiss, S = Slow Samurai, D = Dain. "Passes" was checked with trial cards on `check-card`, which only proves that a card loads and runs: play each part you build on before relying on it.

**General rule, not per card.**
- X works in any mana cost, also {X}{X}, and in the activation cost of any ability ({X} mana, or X counters removed). The decks have no {X} mana ability cost; 156 legal cards do, through the same question. Test it with a made-up card.
- X is an amount kind, with "plus N" and "times N", wherever a computed amount is already allowed, and as a number of targets.
- "Any combination of colours" is one question for the whole amount.

**Refused by name for now:** X on a permanent used by its own entry (107.3m; 142 legal cards enter with counters or have an entry trigger beside {X}: the best follow-up, after milestone 3), X in a delayed trigger (107.3n), "X can't be 0", "spend only black mana on X", X in ward, equip or an attack cost, and an X amount on a spell or ability whose own cost has no X (107.3j-k).

## Risky cases
- **All:** X = 0 is legal (also a spell whose cost is then {0}). Off the stack {X} counts 0 for mana value, on the stack the chosen number, twice for {X}{X} (202.3e, 107.3g). A copy has the same X (707.10), and as many targets as the original: X or a new choice never adds one (601.2c, 707.10c). Cost increases, reductions and commander tax work on the total with X in it; a generic reduction also pays for X (118.7a). Cast without paying the mana cost: X is 0 and isn't asked (107.3b). An X nobody can pay is refused, nothing logged (I15). Cancel leaves no trace.
- **Row 1:** no targets, so hexproof doesn't matter (ruling 2012-07-01, required test). Damage 0 is no damage: no trigger (120.8). The engine has no planeswalkers yet. The selector takes "creature without flying, or planeswalker" and the planeswalker half matches nothing. Don't treat that half as tested; whoever adds planeswalkers owes 120.3c here.
- **Row 2:** the target became illegal: nothing happens. X is read from the spell, never from the mana spent.
- **Row 3 (rulings 2021-07-23):** modes, then X, then up to X targets, each once, artifact enchantments too. X = 0 with the second mode: no targets, legal. **Required tests:** both modes, and every chosen target is gone: nothing happens, the damage included (608.2b); both modes with no target chosen: the damage happens (115.6); one target of two gone: the rest works; any player's commander counts, checked once as modes are chosen. These are reading 1 and the Klauth's Will paragraph of the modes ruling.
- **Row 4:** both cards go to the same place. **Required test (ruling 2023-02-04, asked for by the user):** X is 5 or more, a creature and a land chosen: both to hand works, both onto the battlefield works, one of each can't be answered. They move together, as one event, under your control. A land put there is not your land play (305.4). X = 5 means the announced X, also when the library held fewer than six cards. X = 4: hand only. Everyone sees all revealed cards, nobody the order at the bottom.
- **Row 5 (ruling 2021-07-23, required tests):** it uses the stack. X is the total power of the creatures attacking as it resolves; Klauth gone: the others still count, Klauth doesn't (608.2h). Below zero is 0 (107.1b). The mana survives the end of combat, can't pay for abilities, and is gone next turn.
- **Row 6 (rulings 2014-11-24):** a mana ability; X at most the counters on it, 0 allowed. The mana also pays alternative and additional costs of a Dragon spell, and abilities of a Dragon **on the battlefield** only, not of a Dragon card elsewhere. Left over, it empties as usual (500.5).
- **Row 7 (rulings 2005-02-01):** timing doesn't change; Kentaro must be on the battlefield, so it never helps cast itself from hand. Tax, increases and reductions still apply (118.9d). One alternative cost only, so a "free with a commander" Samurai spell offers three ways to pay. The spell keeps its colours and mana value (118.9c).
- **Row 8 (rulings 2016-09-20):** only a real change to tapped triggers. X may be 0 or more than the library. All Dwarf and Vehicle cards go to the hand, no choice. Declining reveals nothing. Paying {0} for X = 0 is still a payment you must choose (118.5). The whole card fails `check-card` today although each bonus passes alone: it tries both bonuses on one helper creature. Fix the checker, not the card.

**Code map entries (`docs/CODE_MAP.md`):** `cost mana`, `cost removeCounters`, `effect damage`, `effect pump`, `effect destroy`, `effect lookTop`, `effect addMana`, `effect addCounters`, `effect pay`, `effect copySpell`, `trigger attacks`, `trigger becomesTapped`, `trigger castSpell`, `static freeFirstEquip`.
**Search for the rest** (not entries): `ManaCost` (Mana.cs), `SpellTotal`, `AbilityTotal`, `Times` (Costs.cs), `ComputedAmount`, `AmountNow`, `BeginCast`, `ChooseCastTargets`, `CastPayTail`, `CastTail`, `ContinueActivationChoices`, `SpellChoice`, `CastAffordable`, `SpendRank`, `AnyNumberOfTargets`, `AskResolutionPay`, `AffectedId`.

Rows 1-4 are not optional; the rest as under "Size". A row whose X is lost in a copy or a pause counts as not built.

## Versions
Correct INT-14, which says the engine has no {X}. Next free engine version and DECISIONS ID; DSL v0.43, which is open (v0.42 is frozen; if v0.43 was handed to the compiler meanwhile, STATUS says so and the next one is yours); next free PlayerApi minor (new questions: X, a mix of colours; a wider library look). Play's bots must answer them; say so in the report.

## Order with the other slices
One engine slice at a time. **E10, ward, modes, {X}:**
| Slice | Why it comes first |
|---|---|
| E10 | rows 5 and 6 reuse its mana from an attack trigger, its mana that doesn't empty, its counted mana and its named counters |
| Ward | it rebuilds "pay as it resolves" so that any player can pay; row 8 adds X to that. It also takes ward out of the price, so the greatest X no longer depends on the target |
| Modes | Klauth's Will needs its modes, its targets per mode (kept as a list) and its "both instead"; its walkthrough keeps the place for X. It also makes `SpellTotal` take the base cost of the chosen way, which row 7 uses. **Merged 2026-12-24 (0.3.61, D95) without rows 4 and 6 (overload, flashback):** nothing here needs them. The base cost of the chosen way wasn't built either (`SpellTotal` still knows only `free`), so row 7 builds it |

**Klauth's Will is finished here**, as the modes ruling says. All three are merged.
**Left over from the modes review, to do here** (copies' targets change in this slice anyway): `notes/modes-review-probes.cs.txt`, pasted into `ModesTests`. Three of its four tests pass on 0.3.61. The third fails and shows a small fault to fix: a copy with two targeted modes stops asking when the first mode's targets leave with a player.
Convoke comes after: creatures then raise the greatest X, through the same affordability check. Auras and play from exile share nothing that matters here.

## Readings without an official ruling: agreed by the user, 2026-12-24
No rule names either case. Both were checked against the CR and all Wizards rulings, which point the same way.
1. **Green Sun's Twilight, taking nothing:** if a creature or land card was revealed, you must take at least one. The card says "choose", not "you may", and instructions are followed as written (608.2c). The right to find nothing (701.23b) is only for searching. Closest ruling: "you must choose a creature if you control one" (the Ring tempts you, 2023-06-16).
2. **Green Sun's Twilight, a card that is both a land and a creature** (Dryad Arbor): it can be your creature, and you may take another land as well. Closest ruling: Atraxa, Grand Unifier, 2023-02-04, from the same set: a card with two types may be taken for either, "If you choose it as the artifact card, you could also put into your hand a creature card".

Build these; record them in `INTERPRETATIONS.md` as agreed by the user, 2026-12-24, with these sources.

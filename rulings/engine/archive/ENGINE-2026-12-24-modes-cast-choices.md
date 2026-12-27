# Engine ruling — modes, and the other choices made as a spell is cast (601.2b)

Date: 2026-12-24 · **Builder model: Opus. Reviewer model: Opus** (casting, a new decision type, new DSL shapes). **Walkthrough: yes, already written:** `ENGINE-2026-12-24-modes-walkthrough.md` beside this file. The builder doesn't write a second one; where the code contradicts it, stop and say so. **Both checked 2026-12-24 by a second Opus session against the CR, the Wizards rulings and the engine code, and corrected: go.**
Advances: ROADMAP milestone 3. **Base read and probed:** engine `cbe54f5` (on `main` as `943064d`), 0.3.58, DSL v0.41 (`check-card`, plus three played scenarios). **Starts after E10 and then ward are on `main`**; see the end.
Tests, random games, process and report: `notes/engine-slice-checklist.md`. Only what is special to this slice is below.

**In plain terms:** the engine learns "Choose one —", and the three other choices the decks make at the same moment of casting: overload, gift and flashback. What could go wrong: a mode or promise that is forgotten later, when the spell is copied, countered or resolves.

**Size: one builder session.** Only **four** deck cards have modes (Jitte, Return to Nature, Tarrasque, Klauth's Will), not ten; Klauth's Will belongs to the {X} slice. Three cards that choose at the same step of casting share the code, but each brings a mechanic of its own, and E9a needed several sessions for a list like that. So:
- **The slice:** step 1, then rows 1, 2, 3 and 5, in that order (4 cards).
- **If room:** row 4, then row 6. Start one only if it can be finished. What is left becomes its own short slice from this same ruling and walkthrough; no new plan.

## Step 1: two silent holes, before any card
1. **A replacement ability accepts fields it doesn't know.** `"bogus": 1` in a `replacement` ability, in its `replaces` or in its `instead` passes `check-card`. It matters: `damageScope: "combat"` put one level too high loads and prevents **all** damage. Refuse unknown and misplaced fields by name, as every other ability kind does, and in the manifest oracle. If a shipped card then fails, report it; don't loosen the check.
2. **A prevention ignores its source filter.** `"source": {"of": "any", "colors": ["R"]}` with `preventDamage` passes `check-card`, but prevents damage from every source. Played on `943064d`: a red-only shield also stopped 2 damage from a white creature. Only `addDamage` calls `SourcePasses` (`Effects.cs`). Make every damage replacement that accepts `source` read it, or refuse it by name. Test: red damage prevented, white damage dealt.

## Step 2: cards
| # | Card (deck) | Passes today | To build | CR |
|---|---|---|---|---|
| 1 | Return to Nature (V) | destroying a target artifact or enchantment, each as a whole spell | modes on a spell; exiling a target card from **any** graveyard | 700.2a, 700.2c, 601.2b-c, 115.2 |
| 2 | Umezawa's Jitte (F) | the trigger (played: 2 counters for damage to a blocker and a player at once, 4 with double strike); paying a charge counter; -1/-1; 2 life | modes on an activated ability; +2/+2 to the equipped creature | 602.2b, 700.2a, 608.2h |
| 3 | You Look Upon the Tarrasque (V) | +5/+5 with indestructible | preventing all **combat** damage to you and creatures you control; "all creatures your opponents control able to block that creature this turn do so" | 615.1a, 611.2c, 509.1c |
| 4 | Winds of Abandon (F, S) | exiling a target creature, its controller finding a basic land | "creature you don't control"; overload; one search for each creature exiled | 702.96a-c, 118.9, 701.23b, 701.23i, 101.4 |
| 5 | Dawn's Truce (F) | your permanents gaining hexproof | gift a card; **you** gaining hexproof; "if the gift was promised" | 702.174a-b, e, j-k, 702.11c |
| 6 | Prismatic Strands (F) | choosing a colour on resolution | preventing all damage from sources of that colour; flashback, paid by tapping a white creature | 609.7b, 702.34a, 118.3 |

D = Dain, F = Frodo, S = Slow Samurai, V = Vrondiss. Build order: 1, 2, 3, 5, then 4, 6.

**Klauth's Will (V) is not in this slice:** the {X} slice finishes it. Leave ready for it, tested with a made-up card without {X}: "choose one; if you control a commander as you cast this spell, you may choose both instead", one mode with damage to each creature without flying, one with a target. Any player's commander counts, and it is checked once, as modes are chosen (rulings 2021-07-23). Store the targets **per mode as a list**, so that "up to X" only changes how many.

**General rule, not per card.** `modes` holds a number to choose (at least, at most, and a higher "at most" under a condition) and the list of modes; each mode is an ordinary effect list with at most one target word. `check-card` casts or activates the card once **for each mode**, and once for each way to cast it (overload, gift promised and not, flashback); a mode it can't play fails the card. That also covers "one or both", "one or more", "two" and "three" (about 110 printed cards or faces beyond about 370 "choose one" spells). Overload and flashback join the alternative-cost path of E9a (D91). Overload is derived from the printed effects; a card file never writes them twice.

**Refused by name for now:** a modal **triggered** ability (603.3c, about 230 legal cards or faces, none in the decks: a good small slice after milestone 3), the same mode more than once, a cost on a mode (700.2h), pawprints, a mode chosen by an opponent, "that hasn't been chosen", gifts other than a card.

## Risky cases
- **All modes:** a mode without a legal target can't be chosen; if none is left the spell can't be cast (I15, nothing logged). The choice is public, shown on the stack, and never changes, not even with the target (700.2f). A copy has the same modes, and new targets only for those modes (700.2g). If the spell has targets and **all** of them, over all chosen modes, are illegal on resolution, nothing happens, the untargeted mode included (608.2b; reading 1 below). One is still legal: the rest works. A spell or ability whose modes target the same warded permanent twice triggers each ward once.
- **Row 1:** the graveyard card may be anyone's. It left the graveyard: the spell doesn't resolve (608.2b), even if the same card came back (400.7). An artifact enchantment may be hit by either of the first two modes.
- **Row 2 (rulings 2005-02-01, required tests):** the mode, and the target of -1/-1, are chosen on activation. The +2/+2 goes to the creature equipped **on resolution**; Jitte not attached: nothing; Jitte gone: the creature it was last on, if that creature is still there. The other two modes need no creature. The ability works in response to itself: two activations, two modes.
- **Row 3, first mode:** it isn't a fixed group. A creature that comes under your control later this turn is protected, one you lose is not (611.2c). Noncombat damage gets through. **Second mode:** creatures that arrive later must block too (611.2c); it covers every declare blockers step this turn (509.1c). Tapped creatures, "can't block", flying and menace are respected; a cost to block never has to be paid. More than 8 forced blockers (the exact search's limit, D78): with one such attacker the greedy search already finds the true maximum. Test it with 9, also with menace, and don't log the "declared approximation" note there.
- **Row 4:** overloaded, it has no targets, so hexproof, protection and ward don't matter (ruling 2024-01-12), and it can be cast with no creature in play. Cost increases and reductions apply to {4}{W}{W}; mana value stays 2 (same date). A creature that ends up elsewhere, such as a commander, still counts (ruling 2019-06-14); so does a token. The land goes to the creature's last controller, not its owner. Several players: they choose in turn order from the active player (701.23i), then all lands enter together, then all shuffle. Finding nothing is allowed.
- **Row 5 (rulings 2024-07-26, required tests):** the opponent is chosen while casting and draws first, on resolution. Countered: no card, nothing else. Copied: promised to the same opponent. Not promised: hexproof only. Permanents that arrive later get neither keyword (611.2c). Hexproof on you stops opponents' targeting, not your own. **The card's main use, a required test:** an opponent's spell or ability already on the stack that targets you or your permanent finds its target illegal and does nothing (608.2b, 702.11b-c).
- **Row 6:** the colour is chosen on resolution. The source's colour is read when it would deal damage (609.7b), so new sources count, a recoloured one may stop counting, and a multicolour source counts. Your own sources are stopped too. Flashback (rulings 2021-03-19, required tests): exiled however it leaves the stack, also countered; normal timing; works on a card that was never cast. The tapped creature may be summoning sick (302.6 is only about {T} and {Q} in a creature's own ability).

**Code map entries (`docs/CODE_MAP.md`):** `effect destroy`, `effect moveZone`, `effect pump`, `effect grantKeyword`, `effect preventDamage`, `effect mustBlock`, `effect search`, `effect draw`, `effect choose`, `effect copySpell`, `cost tap`, `cost removeCounters`, `replaces damage`, `instead preventDamage`, `keyword hexproof`, `condition controlsCommander`.
**Search for the rest** (not entries): `BeginCast`, `ChooseCastTargets`, `SubmitTargets`, `ContinueActivationChoices`, `AsChosen`, `AlternativeCostRequest`, `ResolveSpellList`, `SpellCopiedEvent`, `MoveSpellToGraveyardOrCeasePausable`, `GraveyardTargetOptions`, `BindingRequirements`, `WhyUntargetable`, `SpellChoice`, `FreeSpell`, `CastableNow`, `SourcePasses`, `RequirementMaximum`, `DetectTargetTriggers`.

If the session runs short, row 5 goes too. Step 1 and rows 1-3 are not optional. Rows 4-6 without a finished copy test count as not built.

## Versions
Next free engine version and DECISIONS ID; the open DSL version (v0.42 unless handed off); next free PlayerApi minor (new questions: modes, gift). Play's bots must answer both; say so in the report.

## Order with the other slices: E10, ward, **modes**, {X}
One engine slice at a time; this one starts from `main` after ward.
| Slice | What it means here |
|---|---|
| E10 (before) | loader tables, `removeCounters`, manifest; not the casting steps. No conflict in meaning |
| Ward (merged 2026-12-24, 0.3.60, D94: `EngineWard.cs`) | targets are no longer priced or filtered for ward, so don't add that anywhere. Its becomes-a-target check, `DetectTargetTriggers`, reads the one flat `Targets` list of the cast, copy, activation and placement events: keep in it the targets of **every** chosen mode, also on a copy, and none for an overloaded spell. Its countering moves a spell through `MoveSpellToGraveyardOrCeasePausable`, so a flashback spell it counters is exiled |
| {X} (after; its plan is `ENGINE-2026-12-24-x-costs.md`) | asks X after the modes and the way to pay, before targets, and **builds Klauth's Will** on the modes made here |
| Convoke (later) | a creature tapped for flashback can't also be tapped for something else |
| Play from exile (later) | casting from another zone; takes **Outpost Siege** |

**Two tests left over from ward, to add here:** `notes/ward-review-probes.cs.txt`, pasted into `WardTests`; both pass on 0.3.60. And the walkthrough's row "two modes, two creatures with ward": ward could test that only with an ability, because no spell the loader took had two targets an opponent controls.

**Modal-looking deck cards kept out:** Outpost Siege chooses a word as it enters (an anchor word, 614.12c), which isn't a mode; its Dragons half passes today, its Khans half needs play from exile. Wyll's Reversal and Strionic Resonator change targets or copy abilities; they need their own slice, and may meet a modal spell or ability (700.2f-g). Druid of Purification and The Eternal Wanderer choose on resolution (608.2d).

## Readings: settled by the rules, nothing left for the user to judge
The first version listed three as open. The second reader found a rule, and for two also a Wizards ruling on closely matching wording. Record them in `INTERPRETATIONS.md` with these sources.
| # | Question | Answer | Source |
|---|---|---|---|
| 1 | Klauth's Will, both modes, and every chosen target is gone | nothing happens, the damage included. No target chosen at all: the damage happens | 608.2b (its Sorin's Thirst example), 115.6; rulings on other modal spells: Cryptic Command 2017-11-17 ("none of its effects will happen"), Brokers Confluence 2022-04-29 |
| 2 | Tarrasque, creatures that show up later in the turn | they are protected too (first mode) and must block too (second mode) | 611.2c: an effect that doesn't change characteristics or control "can affect objects that weren't affected when that continuous effect began", and its example "Prevent all damage creatures would deal this turn". First mode also Surge of Salvation 2023-04-14. No Wizards ruling names the second mode's wording; the rule covers it |
| 3 | Dawn's Truce, the promised opponent leaves the game first | nobody draws; your permanents still get indestructible | 702.174k: the gift "was promised" once the cost was announced; 609.3 for the draw. No Wizards ruling names this case |

Reading 1 is tested here with the made-up card, and again with Klauth's Will in the {X} slice.

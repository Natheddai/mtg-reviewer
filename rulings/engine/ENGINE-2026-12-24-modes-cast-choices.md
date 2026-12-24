# Engine ruling — modes, and the other choices made as a spell is cast (601.2b)

Date: 2026-12-24 · **Builder model: Opus. Reviewer model: Opus** (casting, a new decision type, new DSL shapes). **Walkthrough: yes, already written:** `ENGINE-2026-12-24-modes-walkthrough.md` beside this file. The builder doesn't write a second one; where the code contradicts it, stop and say so.
Advances: ROADMAP milestone 3. **Base read and probed:** engine `cbe54f5`, 0.3.58, DSL v0.41 (`check-card`, plus two played scenarios). **Starts after E10 is on `main`**; order with the other planned slices is at the end.
Tests, random games, process and report: `notes/engine-slice-checklist.md`. Only what is special to this slice is below.

**In plain terms:** the engine learns "Choose one —", and the three other choices the decks make at the same moment of casting: overload, gift and flashback. What could go wrong: a mode or promise that is forgotten later, when the spell is copied, countered or resolves.

**Size, honestly:** only **four** deck cards have modes (Jitte, Return to Nature, Tarrasque, Klauth's Will), not ten. Three cards that choose at the same step of casting share the code and fill the slice: 6 cards and 7 deck lines, 7 and 8 once {X} exists.

## Step 1: a silent hole, before any card
**A replacement ability accepts fields it doesn't know.** `"bogus": 1` in a `replacement` ability, in its `replaces` or in its `instead` passes `check-card`. It matters: `damageScope: "combat"` put one level too high loads and prevents **all** damage. Refuse unknown and misplaced fields by name, as every other ability kind does, and in the manifest oracle. If a shipped card then fails, report it; don't loosen the check.

## Step 2: cards
| # | Card (deck) | Passes today | To build | CR |
|---|---|---|---|---|
| 1 | Return to Nature (V) | destroying a target artifact or enchantment, each as a whole spell | modes on a spell; exiling a target card from **any** graveyard | 700.2a, 700.2c, 601.2b-c, 115.2 |
| 2 | Umezawa's Jitte (F) | the trigger (played: 2 counters for damage to a blocker and a player at once, 4 with double strike); paying a charge counter; -1/-1; 2 life | modes on an activated ability; +2/+2 to the equipped creature | 602.2b, 700.2a, 608.2h |
| 3 | You Look Upon the Tarrasque (V) | +5/+5 with indestructible | preventing all **combat** damage to you and creatures you control; "all creatures your opponents control able to block that creature this turn do so" | 615.6, 611.2c, 509.1c |
| 4 | Winds of Abandon (F, S) | exiling a target creature, its controller finding a basic land | "creature you don't control"; overload; one search for each creature exiled | 702.96a-c, 118.9, 701.23b, 101.4 |
| 5 | Dawn's Truce (F) | your permanents gaining hexproof | gift a card; **you** gaining hexproof; "if the gift was promised" | 702.174a-b, e, j-k, 702.11c |
| 6 | Prismatic Strands (F) | choosing a colour on resolution | preventing all damage from sources of that colour; flashback, paid by tapping a white creature | 609.7b, 702.34a, 118.3 |
| 7 | **Only if {X} is on `main`:** Klauth's Will (V) | damage to each creature without flying, with a fixed number | "you may choose both instead" if you control a commander; up to X targets | 700.2d, 601.2c, 107.3 |

D = Dain, F = Frodo, S = Slow Samurai, V = Vrondiss. Build order as numbered. Without {X}, still build and test "one, or both if you control a commander" with a made-up card, and leave row 7 to the {X} slice.

**General rule, not per card.** `modes` holds a number to choose (at least, at most, and a higher "at most" under a condition) and the list of modes; each mode is an ordinary effect list with at most one target word. That also covers "one or both", "one or more", "two" and "three" (110 printed cards or faces beyond 373 "choose one" spells). Overload and flashback join the alternative-cost path of E9a (D91). Overload is derived from the printed effects; a card file never writes them twice.

**Refused by name for now:** a modal **triggered** ability (603.3c, 231 legal cards or faces, none in the decks: trigger placement belongs to the ward slice; do it next after that), the same mode more than once, a cost on a mode (700.2h), pawprints, a mode chosen by an opponent, "that hasn't been chosen", gifts other than a card.

## Risky cases
- **All modes:** a mode without a legal target can't be chosen; if none is left the spell can't be cast (I15, nothing logged). The choice is public, shown on the stack, and never changes, not even with the target (700.2f). A copy has the same modes, and new targets only for those modes (700.2g).
- **Row 1:** the graveyard card may be anyone's. It left the graveyard: the spell doesn't resolve (608.2b), even if the same card came back (400.7). An artifact enchantment may be hit by either of the first two modes.
- **Row 2 (rulings 2005-02-01, required tests):** the mode, and the target of -1/-1, are chosen on activation. The +2/+2 goes to the creature equipped **on resolution**; Jitte not attached: nothing; Jitte gone: the creature it was last on. The other two modes need no creature. The ability works in response to itself: two activations, two modes.
- **Row 3, first mode:** it isn't a fixed group. A creature that comes under your control later this turn is protected, one you lose is not (611.2c). Noncombat damage gets through. **Second mode:** creatures that arrive later must block too (611.2c); it covers every declare blockers step this turn (509.1c). Tapped creatures, "can't block", flying and menace are respected; a cost to block never has to be paid. More than 8 forced blockers must still give the true maximum for one attacker: the exact search stops at 8 (D78).
- **Row 4:** overloaded, it has no targets, so hexproof, protection and ward don't matter (ruling 2024-01-12), and it can be cast with no creature in play. Cost increases and reductions apply to {4}{W}{W}; mana value stays 2 (same date). A creature that ends up elsewhere, such as a commander, still counts (ruling 2019-06-14); so does a token. The land goes to the creature's last controller, not its owner. Several players: searches in turn order from the active player, then all lands enter together, then all shuffle. Finding nothing is allowed.
- **Row 5 (rulings 2024-07-26, required tests):** the opponent is chosen while casting and draws first, on resolution. Countered: no card, nothing else. Copied: promised to the same opponent. Not promised: hexproof only. Permanents that arrive later get neither keyword (611.2c). Hexproof on you stops opponents' targeting, not your own.
- **Row 6:** the colour is chosen on resolution. The source's colour is read when it would deal damage (609.7b), so new sources count, a recoloured one may stop counting, and a multicolour source counts. Your own sources are stopped too. Flashback (rulings 2021-03-19, required tests): exiled however it leaves the stack, also countered; normal timing; works on a card that was never cast. The tapped creature may be summoning sick (302.6 is only about {T} and {Q} in a creature's own ability).
- **Row 7 (rulings 2021-07-23):** any player's commander counts; it is checked once, as modes are chosen. Both modes, and every chosen target is gone on resolution: the **whole** spell does nothing, damage included (608.2b). No target chosen: the damage still happens (115.6).

**Code map entries (`docs/CODE_MAP.md`):** `effect destroy`, `effect moveZone`, `effect pump`, `effect grantKeyword`, `effect preventDamage`, `effect mustBlock`, `effect search`, `effect draw`, `effect choose`, `effect copySpell`, `cost tap`, `cost removeCounters`, `replaces damage`, `instead preventDamage`, `keyword hexproof`, `condition controlsCommander`.
**Search for the rest** (not entries): `BeginCast`, `ChooseCastTargets`, `SubmitTargets`, `ContinueActivationChoices`, `AsChosen`, `AlternativeCostRequest`, `ResolveSpellList`, `SpellCopiedEvent`, `MoveSpellToGraveyardOrCeasePausable`, `GraveyardTargetOptions`, `BindingRequirements`, `WhyUntargetable`.

If the session runs short, drop from the bottom: row 6, then row 5. Step 1 and rows 1-3 are not optional. Rows 4-6 without a finished copy test count as not built.

## Versions
Next free engine version and DECISIONS ID; the open DSL version (v0.42 unless handed off); next free PlayerApi minor (new questions: modes, gift). Play's bots must answer both; say so in the report.

## Order with the other slices
One engine slice at a time; this one starts from `main` after whichever is merged.
| Slice | Shared code | Rule |
|---|---|---|
| E10 | loader tables, `removeCounters`, manifest; not the casting steps | E10 first; no conflict in meaning |
| Ward | target choice and its pricing (`SubmitTargets`, `AbilityTargetOptions`, `LegalTargetOptions`) | **Never beside each other.** Either order works, ward first is simpler: this slice then never prices a target |
| {X} | the same announcement step and the cast record | Not beside. Modes come first in the announcement, then costs and X. Whichever is second builds Klauth's Will |
| Convoke | paying by tapping creatures | A creature tapped for flashback can't also be tapped for something else |
| Play from exile | casting from another zone | That slice takes **Outpost Siege** |

**Modal-looking deck cards kept out:** Outpost Siege chooses a word as it enters (an anchor word, 614.12c), which isn't a mode; its Dragons half passes today, its Khans half needs play from exile. Wyll's Reversal and Strionic Resonator change targets or copy abilities; they need their own slice, and may meet a modal spell or ability (700.2f-g). Druid of Purification and The Eternal Wanderer choose on resolution (608.2d).

## Readings for the user: no official ruling, the rules text decides
1. **Klauth's Will, both modes:** if you chose artifacts or enchantments and all of them are gone when it resolves, the damage doesn't happen either (608.2b).
2. **Tarrasque:** creatures that show up later in the turn are also protected (first mode) or also have to block (second mode) (611.2c).
3. **Dawn's Truce:** the opponent you promised the card to leaves the game first: nobody draws, but your permanents still get indestructible, because the gift was promised (702.174k).
Build these; record them in `INTERPRETATIONS.md` as the reviewer's reading until the user confirms.

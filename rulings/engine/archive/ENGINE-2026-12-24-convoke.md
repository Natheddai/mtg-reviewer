# Engine ruling: convoke, and what happens as a cast is paid

Date: 2026-12-24 · **Builder model: Opus. Reviewer model: Opus** (casting, pause and resume, new DSL shapes). **Walkthrough: written, `notes/convoke-walkthrough.md`.** The builder writes no other; where the code contradicts it, stop and say so. **Both checked 2026-12-24 by a second Opus session against the CR, the Wizards rulings and the engine code, and corrected: go.**
Advances: ROADMAP milestone 3 (part of R-7; engine O-55). Base read and probed: engine `943064d`, 0.3.58, DSL v0.41 (29 trial cards through `check-card`; short casts played by both sessions, see step 1). **E10, ward, modes and {X} are on `main` now (0.3.62); updated for them 2026-12-24:** step 1, the versions, the Order table and walkthrough §0.
**Built and merged 2026-12-24, 0.3.63 (`2d360ac`; `ENGINE-2026-12-24-c495a70-review.md`): step 1, rows 1 to 3, improvise. Open: row 4, Banner of Kinship, by this ruling and walkthrough §9; the Builder project decides when.** Its counted number, `EntryAmountKinds` and `EntryCounterKinds` are untouched by the build.
Tests, random games, process and report: `notes/engine-slice-checklist.md`. Only what is special to this slice is below.

**In plain terms:** the engine learns to let you tap creatures to help pay for a spell. It also fixes two mistakes in paying with special mana that are in your decks today (E10 fixed a third). What could go wrong: a creature that pays twice, or more creatures tapped than the spell costs.

**Size: one builder session.** Only **two** deck cards have convoke, both in Slow Samurai. Path of Ancestry is added because its missing part sits in the same payment step. A fourth is there if there is room. For later: 104 legal cards have convoke, and it is the only thing missing on 33 of them (compiler count, 2026-12-19).

## Step 1: three mistakes in today's payment, before any card
All were played on `943064d`, with made-up cards of the same shape; read again in 0.3.62, whose code there is the same. All sit in code convoke must build on (`EngineManaPayment.cs`, `EngineAffordable.cs`). **After E10 (0.3.59) the first two are still there. The third is fixed** (`Plus` keeps the tagged mana, `Test_E10_PilesPayBesideLands`), so for it add only the test with the real card.

| Card today | What happens | Right |
|---|---|---|
| Fíli and Kíli, Joyous (Dain): its two {R} "only for Dwarves…" are in the pool, one Plains is untapped, a {1}{R}{R} Dwarf is cast | The offer says affordable. The engine never asks about the Plains and goes straight to a payment that can't be made. The player can only cancel and tap the Plains by hand | the Plains is offered, and the cast works (601.2g, 106.6) |
| Carnelian Orb of Dragonkind (Vrondiss): a Dragon is cast and the Orb is tapped **while paying** | the Dragon has no haste. Tapped beforehand, it does | haste both ways (106.6) |
| Carnelian Orb again: its {R} is **already in the pool**, only Plains are untapped, a {2}{R} Dragon is cast (found by the second reader) | The offer says affordable and suggests two Plains; that suggested answer is refused, and so is every other. With enough red lands it works only by paying as if the Orb's mana weren't there | the suggestion works, and the Dragon has haste (601.2g, 106.6) |

Causes: `SourcesRequest` and `CheckSourcesAnswer` leave out all restricted mana, while `CastAffordable` counts what this spell may use; `CommitSources` adds a source's mana without its tag; `Plus` builds a new pool without the tagged mana of the old one, so `CheckSourcesAnswer` and `Projected` lost it as soon as one source was chosen (fixed in E10). The third also touches abilities and payments on resolution, which share that check, and E10's mana that stays until end of turn if that is kept as a pile: test one of each. Fixing the first alone runs into the third. Haven of the Spirit Dragon makes restricted mana too, so it should have the first problem; not played. **Make each a test with the real card.** The first now also reaches {X}: the greatest X counts restricted mana this spell may use, and the payment then can't be made (played in the {X} review: {R}{R} from Fíli and one Plateau, X up to 2 offered, nothing pays). Test it with a made-up {X} Dwarf spell.

**Carried from the E10 review** (`ENGINE-2026-12-24-4f56a20-review.md`), small, in the same step. Tests to paste: `notes/e10-review-probes.cs.txt`; the first two fail today.
- **A mana ability that sacrifices its source and rolls a die, used while paying,** gives its mana and never rolls. `CommitSources` calls `RollWithMana` only when the source stays; the sacrifice path (`StagedSourcesTail`) has no roll. It must roll once the mana is added (605.3b).
- **"Whenever one or more creatures you control deal combat damage to a player"** must trigger once for each player hit, each trigger with that player's damage only (603.2c; rulings 2019-10-04 Keeper of Fables, 2023-09-01 Alela, Cunning Conqueror). `QueueWatcher` keeps the first hit and adds all amounts. Without a recipient it stays one trigger.
- **`check-card` wrongly fails Shattered Angel:** `DriveEntries` puts its blank land in under player 0 only. Put it under player 1 when the source says `opponent` (`COMPILER-2026-12-24-8e6059a-review.md`). The same kind of fault: with Magda in the file it fails **Thorin, Company's Leader**, because `SmokeWatchers` never lets an attack through to a player (`ENGINE-2026-12-24-5305ba7-review.md`, finding 3).

**Carried from the {X} review** (`ENGINE-2026-12-24-3952d10-review.md`), small, in the same step. Tests to paste into `XCostTests`: `notes/x-review-probes.cs.txt`; the first four pass today, the last one fails.
- **Card text that hides X:** a spell that puts X +1/+1 counters says "a +1/+1 counter", and scry X says "Scry 1". Both play right. `check-card` also fails scry X ("resolved and changed nothing"), because `CheckModes` doesn't count a scry as something happening.
- **`PLAYER_API.md` §4m** says that after X the target question offers only targets that can still be paid for. It offers every legal target and refuses one that costs too much. Correct the sentence.
- **D96, one limit to declare:** a copy's several targets are chosen all new or all kept. 707.10c lets the player change some and leave others, also illegal ones.

## Step 2: cards
| # | Card (deck) | Passes today | To build | CR |
|---|---|---|---|---|
| 1 | Obelisk of Urd (S) | everything except convoke | convoke | 702.51, 601.2f-h |
| 2 | The Wandering Rescuer (S) | flash, double strike; hexproof for **all** your other creatures | convoke; "other **tapped** creatures you control" | 702.51, 110.5, 613.1f, 702.11b |
| 3 | Path of Ancestry (V) | tapped entry; one mana of your commander's colours; a haste rider on other mana | a rider on commander-colour mana that **triggers** when the mana is spent; "shares a creature type with your commander" | 106.6, 603.7a, 603.7e, 205.3m, 903.3e |
| 4 | **If room:** Banner of Kinship (S) | the type choice; +1/+1 for each fellowship counter | entering with a **named** counter; a **counted** number that uses the type just chosen | 614.1c, 614.12, 607.2d, 122.6 |

S = Slow Samurai, V = Vrondiss. "Passes" means `check-card` accepts the card or that part of it; play each part you build on. Build in this order: Samurai +2, Vrondiss +1, and Samurai +1 with row 4.

**General rule, not per card.**
- `convoke` is a keyword on any spell. The payment takes "which permanents, and may they pay for colour?" as data. **Improvise** (702.126, 23 legal cards) is the same with artifacts and generic mana only: accept it too if that takes no more than that data and one made-up test card.
- A rider on mana takes either a keyword (today) or a list of effects (new), on every `addMana` and on `addManaIdentity`. `sharesTypeWith: commander` is a field of the spell selector there.
- `state: tapped` or `untapped` becomes legal in what a static affects. Attached, attacking and blocking stay refused there.

**Refused by name for now:** delve (it exiles cards, 702.66), a permanent or effect that **gives** convoke or improvise (14 and 4 legal cards), "each creature that convoked it" (6).

## Risky cases
Rulings on convoke are dated 2024-01-12 (Obelisk of Urd) unless a date is given. Each is a required test.
- **What a creature pays:** {1}, or one mana of one of its colours; a multicoloured creature, your choice. A colourless creature pays only {1}. Nothing pays for {C} (702.51a names coloured and generic mana only). It isn't mana: nothing enters the pool, and nothing that reads "mana spent" sees it.
- **Which creatures:** any untapped creature you control, also one that came this turn. {T} rules about summoning sickness don't apply. "You control", "creature" and its colours are read as they are now (I21, I23): a stolen creature, an animated artifact, a recoloured creature.
- **Never more than the cost:** a tap that pays for nothing is refused (ruling 2024-09-20, the Rescuer). With {3}{W}{W}: at most five creatures, and at most three that aren't white.
- **Once each:** a creature tapped or sacrificed for mana during the same cast can't convoke too (ruling). Flashback by tapping (Prismatic Strands) isn't built; the slice that builds it must not let the same creature do both.
- **After the total is known:** cost reductions first, then convoke (702.51b, example Siege Wurm: {5}{G}{G} with {2} less is {3}{G}{G}, paid by at most two green and three other creatures). Commander tax and alternative costs can be paid with creatures. The mana cost and mana value don't change.
- **{X} (rulings 2024-01-12, March of the Multitudes):** X is chosen first; creatures raise the greatest X on offer, and the question's text (`XText`) says that they are counted.
- **The player is asked even if mana alone is enough,** because tapping creatures instead is a real choice. Not asked with a total of {0} or no creature that could pay.
- **Attackers and blockers** keep attacking and blocking when tapped. "Becomes tapped" triggers (Magda, Dain) go on the stack above the spell, and the Treasure comes too late to help pay.
- **Row 2:** hexproof follows the creature's status live: gained as it is tapped, lost as it untaps. The Rescuer doesn't protect itself. **The card's main use, a required test:** cast in response to an opponent's removal spell, tapping the creature it targets; that spell then finds an illegal target (608.2b, 702.11b). Your own spells may still target them.
- **Row 3 (rulings 2020-11-10 and 2023-07-28):** one trigger for **each** mana spent, each a separate scry 1. It resolves before the spell, also if the spell is countered. Casting the commander itself with the mana: you scry. Two commanders: either counts. Types are checked as the spell is cast, wherever the commander is: its types as they are now, in every zone (903.3e); the engine has nothing yet that changes types off the battlefield, so there the printed ones are right. A commander an opponent controls is still yours. It is a delayed trigger, so "triggers an additional time" (Bifur) doesn't double it (603.2d). No trigger for a noncreature spell, an Adventure half, or an ability's cost. Path gone in the meantime: still triggers. No commander, or a commander with no colours: no mana.
- **Row 3 with row 1:** a creature tapped for convoke isn't Path's mana; only mana really spent counts.
- **Row 4:** the type is chosen first, then counted. Creatures entering at the same time don't count (ruling 2024-04-12, Sheriff of Safe Passage). Zero is allowed. The counters stay when creatures leave. The bonus also applies to creatures that arrive later. A counter-doubling effect, if the engine has one by then, applies (122.6).

`check-card` casts a convoke spell twice: with mana only, and with as many creatures as it can use; a spell with {X} goes through `CheckModes.Play`, so there too. **Random games:** creatures tapped for convoke, casts paid partly with creatures and partly with mana, and Path scries; none may be 0 over the 1,000. New cards get a deck of their own, like `XDeck`, and their file prefix is left out of the older groups (`Pool` in `FuzzTests.cs`), or older cards drop out of the games. `ValidateState`: symbols paid by creatures, by mana and by life add up to the total, none twice.

## Code map entries (`docs/CODE_MAP.md`)
`effect addMana`, `effect addManaIdentity`, `effect scry`, `cost tap`, `trigger becomesTapped`, `static grantKeyword`, `keyword hexproof`, `keyword flash`, `instead choose`; row 4: `effect enterWithCounters`, `static modifyPT`.
Not in the map, search the name: `RequestManaPayment`, `SubmitMana`, `RunCastPay` (Engine.cs); `SourcesRequest`, `CheckSourcesAnswer`, `CommitSources`, `CastAffordable`, `Projected`, `AffordableWithSources`, `RecheckPaymentAfterLeave`, `PaymentGuardForTest` (EngineManaPayment.cs); `PlanSources`, `PriceActions`, `Plus`, `PaysWithUnits`, `Feasible`, `PlanFor`, `Priced` (EngineAffordable.cs); `SpendRank`, `RidersFor`, `PileFor`, `ManaTagEffect` (EngineManaTags.cs); `CommanderIdentity`, `IsCommander`, `DerivedTypes` (Effects.cs). Row 4: `EntryCounterKinds`, `EntryAmountKinds` (Dsl.cs), `ApplyRemainingSelfEntries`, `TokenEntering`. New code goes in `EngineConvoke.cs`.
`docs/INVARIANTS.md`: read it whole, this is a commit-path slice. Most at stake: I3, I8, I15, I18, I21, I23, I24.

**If the session runs short, drop in this order:** improvise, row 4 (Banner of Kinship), row 3 (Path of Ancestry). Step 1 and rows 1-2 are not optional. A dropped row goes to the next slice with room, with this ruling as its plan.

## Records
- DSL: v0.43, open since modes (if it was handed to the compiler meanwhile, STATUS says so and the next one is yours). Next free engine version and DECISIONS ID. PlayerApi: next minor after 1.18.0. Close O-55; R-7 keeps delve, "spend as though" and other mana abilities while paying.
- DECISIONS, two declared approximations: a cast that can't be finished after a player leaves (walkthrough §5); row 4's order of choice and count isn't offered as a 616.1 choice.
- For Play's next re-pin: the question about mana sources can now list creatures, and must be answered with them when mana alone isn't enough. The suggested answer always works.
- For the compiler: `convoke` as a keyword, and the rider with effects.

## Order
**E10, ward, modes, {X} (all merged), then this slice, then Auras, then play from exile.** One engine slice at a time.
| Slice | What this one needs from it |
|---|---|
| E10 | it changes the mana piles (mana that stays until end of turn) and builds named counters for row 4 |
| Ward | it takes ward out of the total |
| Modes | it puts all choices into one chain of questions; its flashback by tapping a creature was not built |
| {X} | it finds the greatest X with the same affordability check that convoke extends |
| Auras, play from exile | nothing, either way |

**Why before Auras (decided 2026-12-24):** nothing in either waits for the other, and each finishes three deck cards, four with room. Convoke works in the code {X} has just changed. Its cards are for Slow Samurai and Vrondiss, the two decks furthest behind; the three Auras are for Frodo, the deck furthest ahead. Auras opens far more legal cards (about 1,190 against 33 to 104) but that serves milestone 5, not this one. If convoke has to wait, step 1 should not: it is small, stands alone, and can be added to any engine slice before this one.

## Left out, and why
None of these was planned elsewhere; none shares the payment code.
- **Glóin, Dwarf Emissary (D):** its costs work today ({T} and sacrificing a Treasure pass). It needs goad, "historic" on a cast trigger, and "once each turn" on one.
- **Crown of Gondor (S):** its bonus and equip pass; it needs the monarch. **Taurean Mauler (V):** its trigger loads; it needs changeling, which gets its own slice.
- **Rhythm of the Wild (V):** riot and "can't be countered". **Helm of the Host (D, F), Cadric (D):** token copies.

## Readings for the user
None. Each case above has a rule number or a Wizards ruling.

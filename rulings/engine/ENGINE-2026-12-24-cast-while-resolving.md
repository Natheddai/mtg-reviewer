# Engine ruling: casting a card while something resolves

Date: 2026-12-24 · **Builder model: Opus. Reviewer model: Opus** (casting, pause and resume, a new decision type, new DSL shapes). **Walkthrough: written, `notes/cast-while-resolving-walkthrough.md`.** The builder writes no other; where the code contradicts it, stop and say so. **Both checked 2026-12-24 by a second Opus session against the CR, the Wizards rulings and the engine code, and corrected: go.**
Advances: ROADMAP milestone 3. Base read and probed: engine `943064d`, 0.3.58, DSL v0.41 (trial cards through `check-card`, and a throwaway prototype of the nested cast that was played; see the walkthrough §1). **E10, ward, modes, {X}, convoke, Auras and play from exile are on `main` now (0.3.65); updated for them 2026-12-24:** step 0, Records, Order and walkthrough §0.
**Built and merged 2026-12-24, 0.3.66 (`e047260`; `ENGINE-2026-12-24-a3be3f9-review.md`): step 0, rows 1 and 2, in DSL v0.44. Open: row 3, Mosswort Bridge, by this ruling and walkthrough §9; it is in no slice yet.** Next: `ENGINE-2026-12-24-left-over-cards.md`.
Tests, random games, process and report: `notes/engine-slice-checklist.md`. Only what is special to this slice is below.

**In plain terms:** the engine learns "you may cast a spell from your hand without paying its mana cost" in the middle of another card's effect. That finishes three deck lines, and a fourth if there is room. What could go wrong: the first card starts over, or never finishes, when the free cast is taken back or interrupted.

**Does it fit one builder session? Yes, by my estimate, for rows 1 and 2:** one new effect and one new question; the cast itself uses the steps that exist. **Row 3 is expected to drop:** it shares only the last step and needs face-down exiled cards, which the engine doesn't have. Don't start it unless it can be finished; what is left becomes its own short slice from this ruling.

## First: step 0, one old fault from the play-from-exile review
Before any card (`ENGINE-2026-12-24-a16e30c-review.md`). Two tests to paste, both fail today: part 1 of `notes/play-from-exile-review-probes.cs.txt`.
- **A source that has left is read as having no colour** (608.2h, 113.7a). Played: a red creature dies and its own trigger deals damage. Torbran (Dain) doesn't add 2, and the trigger may target a creature with protection from red (702.16b). A Dragonhawk that left does the same. Old, not from play from exile; O-42 says such a source has its **printed** colours, but `EffectHooks.SourceColors` returns nothing once the object is gone. Its readers: protection from damage and `DamageSourceView` (`Effects.cs`), the target check (`Engine.cs`), `AbilityAsSpell`.
- Give it the colours the source last had. If that takes more than a small change, its printed colours are enough, as O-42 says. A new field in the log is left out when unset, so older games stay byte for byte the same.
- Not required, name it in the report if you leave it: when a source changed controller after its ability was made, lifelink and "a source you control" go by the ability's controller, not the source's (702.15b).

## Cards
| # | Card (deck) | Passes today | To build | CR |
|---|---|---|---|---|
| 1 | Rishkar's Expertise (V) | the draw, whole ("greatest power among creatures you control") | the free cast, mana value 5 or less | 608.2g, 118.9, 202.3e |
| 2 | Buster Sword (F, S) | +3/+2, equip, the trigger with the draw | the free cast, limited by "that damage" | 608.2g, 608.2h, 603.2 |
| 3 | **If room:** Mosswort Bridge (V) | {T}: add {G}; an entry trigger that looks at four cards and takes one **into the hand**. Tapped entry not probed | hideaway 4 (exile face down, who may look); "total power 10 or greater" as an effect's condition; playing that card, lands too | 702.75a, 406.3, 406.3a, 607.2a, 305.2-305.3 |

F = Frodo, S = Slow Samurai, V = Vrondiss. "Passes" means `check-card` accepted that part as a trial card; play each part you build on. Rows 1 and 2 belong together and never drop: Frodo +1, Samurai +1, Vrondiss +1; Vrondiss +1 with row 3.

**General rule, not per card.** One effect, `castFree`, in spell, triggered and activated lists: `from: "hand"`, a spell filter (types, subtypes, colours), a mana value limit that is a number or a computed amount (`<=` or `=`), always `optional`. By text search about 35 legal cards say this, among them Sram's, Yahenni's and Baral's Expertise, Glamdring and Maelstrom Archangel. Cascade (54), discover (33) and hideaway (15) end in the same step; leave room for another `from`, don't build them.

**Refused by name for now:** any other `from` (exile only with row 3), more than one spell, "cast a copy", an opponent casting, "by paying …" instead of free, and "once during each of your turns, you may cast" (a permission, not a resolving effect).

**No other unfinished deck card shares this code.** I looked at all of them. Wyll's Reversal and Strionic Resonator also act on the stack, but they change targets and copy abilities.

## Risky cases
Each is a required test. Rulings: Rishkar's Expertise 2017-02-09, Buster Sword 2025-06-06, unless another card is named.
- **When:** only as the effect resolves; not used then, it is gone. Card-type timing is ignored, so a sorcery works during combat and on another player's turn (also Omnispell Adept 2018-10-05). **Prohibitions still count** (601.3): with Rule of Law (Frodo) and one spell already cast this turn, or after Silence, nothing is offered.
- **Nobody gets priority in between** (608.2g). The first card finishes, then state-based actions, then waiting triggers, then the active player's priority (117.3b, 117.5). A creature with lethal damage is still there during the cast (ruling: Electrodominance 2024-04-12, a made-up card here). An empty library: the draw fails, the free cast still happens, then the player loses (704.3, 704.5b).
- **Triggers wait and go on together:** those from the draw and those from the cast, whatever their order. They sit above the free spell and resolve before it.
- **Free means free of the mana cost only** (118.9d): additional costs and cost increases are paid, mana abilities included (605.3a). Real cards: Big Score and Seize the Spoils (Vrondiss) with Expertise. The discard is paid; with no other card in hand they aren't offered.
- **No second alternative cost** (118.9a): no overload, no Flawless Maneuver question. Gift is an additional cost (702.174a), so it is asked. Modes and targets are chosen as usual; without a legal target the spell isn't offered.
- **{X} is 0** (107.3b), without a question. Magmaquake has mana value 2 in hand (202.3e).
- **Mana value** is the printed one: no increases, reductions or tax. A commander in **hand** is allowed, without tax, and doesn't raise it (903.8). A land never is.
- **A split card** (none in the decks): its mana value in hand is that of both halves together, then either half may be cast (202.3d, 709.3a; ruling Rishkar's Expertise 2017-04-18). If the engine has no split cards yet, nothing to do.
- **An adventurer card** may be cast as either half, and the **half's own** type and mana value count (716.3a; ruling 2026-06-29, Bofur, Reliable Guardian, about Gandalf, Party Guest). The offer names the half.
- **It is a real cast:** "whenever you cast" triggers, spells-this-turn counts it, it can be countered.
- **Row 1:** a card drawn by it can be cast. No creatures: draw nothing, still cast. The Expertise is on the stack during the cast: a free counterspell (made-up) may target it, and then has an illegal target (608.2b). A copy of the Expertise gives its controller a cast too.
- **Row 2:** "that damage" is what was dealt to that player, after replacement and without what a blocker took from a trampler. The limit is fixed by the event and doesn't change if the Sword or the creature is gone (113.7a). Double strike: two triggers, each with its own number. Test with damage other than 1, and with a card of exactly that mana value and one above. Damage 0 is no trigger (120.8).
- **Row 3 (rulings 2022-04-29; Collector's Cage 2024-04-12):** exiling one card is not optional. The player who exiled it, and everybody who has controlled the Bridge since then, may look at the card, also later (406.3, 702.75a); nobody else, not even its owner. Power is counted as the ability **resolves**; under 10, nothing happens. A land may be played only on your own turn and only with a land play left, and uses it (305.2a-b, 305.3); step and stack don't matter. The Bridge gone in response: the ability still finds the card. A new Bridge finds nothing of the old one (400.7). Not played: the card stays, and can be played by a later activation. It is turned face up just before it is played (406.3a).

`check-card` must drive it: the free cast taken once and declined once; for row 2 with damage that allows a card.
**Random games:** counted and never 0 over the 1,000: free casts made, declined, and taken back; free casts with an additional cost paid.

## Code map entries (`docs/CODE_MAP.md`)
`effect draw`, `effect discard`, `effect castFromGraveyard`, `effect pay`, `effect choose`, `cost discard`, `trigger castSpell`, `trigger dealsDamage`, `static cantCast`; row 3: `effect lookTop`, `effect moveZone`, `condition controls`.
Not in the map, search the name: `BeginCast`, `ChooseCastTargets`, `ContinueCastCosts`, `RequestManaPayment`, `SubmitMana`, `SubmitManaSources`, `RunCastPay`, `CastPayTail`, `CastTail`, `SubmitCancel`, `RunAbilityEffects`, `PendingEffectChoice`, `AskResolutionPay`, `CastProhibited`, `SpellDiscardPayable`, `CastAffordable`, `SpellChoice`, `LeavePlayer`, `RecheckPaymentAfterLeave`, `RecheckEffectChoiceAfterLeave`, `IsAbilityRequest`, `ReadsHiddenOrRandom`, `Redact`. New code goes in `EngineCastWhileResolving.cs`.
`docs/INVARIANTS.md`: read it whole, this is a commit-path slice. Most at stake: I7, I8, I15, I18, I24.

## Records
- DSL: v0.43 is still open unless it was handed off (STATUS says so; check on GitHub before the push). Next free: DECISIONS D100, engine 0.3.66, PlayerApi 1.22.0.
- For Play's next re-pin: one new question (which spell to cast free, or none), then the usual cast questions while another card is still resolving. "Cancel" there goes back to that question, not to priority. Bots must answer both and must not cancel for ever.

## Order
**E10, ward, modes, {X}, convoke, Auras, play from exile (all merged), then this slice.** One engine slice at a time.
| Slice | What this one needs from it |
|---|---|
| E10 | its step 2: "that damage" on a combat damage trigger. Today it loads and gives 1 |
| Ward | a targeted free spell must not be priced for ward; ward then triggers on it like any other |
| Modes, {X} | both rewrite the first steps of a cast, which this slice enters from a new side |
| Convoke, Auras | nothing. One test each: convoke pays an increase; an Aura cast free |
| Play from exile | **rows 1 and 2: nothing.** Row 3 uses its land play from exile (walkthrough §0) |

**Why last (decided 2026-12-24):** convoke, Auras and play from exile finish three deck lines each, four with room, and so does this one, but its fourth (Mosswort Bridge) needs play from exile first. Nothing waits for this slice, and it wraps the payment and stack steps that convoke changes, so building it once, on their final shape, is less work. Moving it up would gain no deck line and would send three checked plans back for a second look.

## Deck cards no plan covers yet
From the compiler's deck report at `8e6059a` (C9a merged): 62 unfinished cards, 41 of them in a plan (this one included), **21 in none**. Checked card by card against every plan. Dáin Ironfoot is missing from `notes/deck-cards-unsupported-after-e8b.md`, which lists 74. "Probed" means a trial card on 0.3.58; the rest is read from the card text.

| Card (deck) | What blocks it |
|---|---|
| Dáin Ironfoot (D) | "when you do, attach it to target creature" for the token just made; giving a keyword to "each equipped attacking creature" (probed: the group is refused; the Axe token itself passes) |
| Taurean Mauler (V) | changeling (702.73) only; its counter trigger passes (probed) |
| Glóin, Dwarf Emissary (D) | goad (701.15); a historic filter and "once each turn" on a cast trigger (probed; sacrificing a Treasure as a cost passes) |
| Rhythm of the Wild (V) | "can't be countered" as a static (probed); riot, given to others: a choice as they enter (702.136; as a printed keyword refused too, probed) |
| Sensei Golden-Tail (S) | a named counter on a target from an activated ability (probed); giving bushido and a creature type with no end |
| Dwarven Vigilantes (D) | an "attacks and isn't blocked" trigger (no such event); "assigns no combat damage this turn" |
| Druid of Purification (V) | every player in turn chooses a permanent, then all are destroyed together |
| Helm of the Host (D, F) | a "beginning of combat" trigger (probed); a token copy of the equipped creature, not legendary, with haste (probed) |
| Cadric, Soul Kindler (D) | a token copy of the creature that entered (probed; the "pay {1}" trigger passes); no legend rule for your tokens; sacrifice it at the end step |
| Lorehold Archivist // Restore Relic (D) | preparation cards (723): a new layout, and casting a **copy** of a spell at normal timing; a token copy of an exiled card |
| Chaos Dragon (V) | "beginning of combat" (probed); every player rolls, results compared; can't attack certain players |
| Strionic Resonator (F) | copying a triggered ability (probed), with new targets |
| Wyll's Reversal (V) | new targets for a spell **or ability**; copying either; the die table itself exists |
| Mountain Stronghold (D), Cathedral of Serra (D) | "bands with other legendary creatures" (702.22): attack in bands, and who divides damage. Two cards, one large combat change |
| Crown of Gondor (S) | the monarch (726; probed); a cheaper equip for the monarch. The bonus passes |
| Barbarian Class (V) | Class levels (717; subtype refused, probed); "roll one more and ignore the lowest"; a required test with Vexing Puzzlebox: an ignored die gives no counters and triggers nothing (706.6; ruling 2022-06-10) |
| Summon: Yojimbo (S) | Sagas (715; subtype refused, probed), here on a creature; an attack tax that lasts until your next turn |
| The Wandering Emperor (S), The Eternal Wanderer (S) | planeswalkers (type refused, probed): loyalty, being attacked and damaged |
| Leonardo, Sewer Samurai (S) | sneak (702.190), finality counters (122.1h), casting from the graveyard by a static |

**Groups that share code, for choosing the next slices:** token copies with a beginning-of-combat trigger (Helm, two deck lines; Cadric; the step also serves Chaos Dragon); copying and retargeting on the stack (Strionic, Wyll's); small separate shapes (Mauler, Glóin, Sensei, Vigilantes, Dáin Ironfoot, Druid, Rhythm). My advice is token copies first, then the small shapes.
**May join this list:** Mosswort Bridge (row 3 here), and rows the plans mark "if room" or as first to drop: Banishing Slash and Underdark Rift (E10), Winds of Abandon and Prismatic Strands (modes), Banner of Kinship (convoke), Konda's Banner (Auras), Mystic Forge (play from exile), and {X}'s Klauth, Depala, Kentaro and Crucible. Ossification and Dragonhawk are built.

## Readings for the user
None. Each case above has a rule number or a Wizards ruling.

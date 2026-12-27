# Engine ruling: planeswalkers, in two slices (The Wandering Emperor, The Eternal Wanderer)

Date: 2026-12-24 · **Builder model: Opus. Reviewer model: Opus** (combat, replacement, costs, copies, the DSL schema). **This page is also the walkthrough:** "Design" below; no second one and no stop before code. Where the code contradicts it, stop and say so.
Advances: ROADMAP milestone 3. Read and probed at engine `344d179` (0.3.68, DSL v0.44); the slices before this one (`REVIEWER_STATUS.md`, "Next 3 slices") will have moved it, so look names up again. **Read again at 0.3.72 (PR 49, DSL v0.46 open): it still fits; what changed is marked 0.3.72.** **Slice 1 is merged (PR 50, 0.3.73, D107). Slice 2 read again against it: it still fits; what changed is marked 0.3.73.** Tests, random games, process and report: `notes/engine-slice-checklist.md`. Order by the user (12-24): the general rule, these two cards first, two slices if one is too big.

**In plain terms:** the engine learns planeswalkers. They come in with loyalty, use one ability a turn, can be attacked and damaged, and go to the graveyard at 0. The first slice builds the rule, the second the two Slow Samurai cards, Banishing Slash and Druid of Purification (four deck lines). What could go wrong: damage or an attack that lands on the player instead of the planeswalker, or older cards that treat the two as the same.

**Why two slices:** the rule touches loading, costs, damage, combat, the player API and the preview; the cards need five shapes no ability has yet. Each slice can merge alone: after the first the rule is complete, and a planeswalker whose abilities the engine already knows simply works. **A half rule never merges:** no planeswalker card loads as supported while it can't be attacked and damaged.
**Why it is general:** 320 legal planeswalkers, and about 290 other cards that say "creature or planeswalker".

## Slice 1: the rule (no deck line; one if there is room)
| # | What | CR |
|---|---|---|
| 1 | The card type, `loyalty`, entering with that many loyalty counters | 306, 209.1, 306.5b, 110.4 |
| 2 | Loyalty abilities: cost [+N], [0], [−N]; when, and one a turn | 606, 306.5d |
| 3 | Damage to a planeswalker; 0 loyalty | 120.3c, 306.8, 704.5i |
| 4 | Being a target: "any target", "creature or planeswalker", "target permanent" | 115.4 |
| 5 | Being attacked, and what combat damage does then | 506.2-506.4, 508.1b, 508.5, 510.1b, 702.19 |
| 6 | Attack costs that name planeswalkers, and those that don't | 508.1d, 508.1h |
| 7 | **If room:** The Wandering Emperor (S), whole, as in slice 2 | |

**Drop first:** row 7. Rows 1 to 6 never drop. Out of room before row 6 is done: push, leave the type refused by name, write the hand-off and finish in the second session.
Test cards: a made-up planeswalker with "+1: You gain 3 life", "0: Draw a card", "−1: Add {R}{R}" and "−2: 2 damage to any target" (all four effects pass `check-card` in an activated ability today), and one real, whole planeswalker the engine can already play, if you find one. Its text comes from `relay/oracle/`, never from memory.

**Goad is built (0.3.71, D105, `EngineGoad.cs`), and row 5 must take planeswalkers into it** (701.15b; Wizards 2023-06-16):
- `RequirementsObeyed` is asked about a player. Ask it about what is attacked: any planeswalker obeys "attacks if able" only, never "a player other than the one who goaded", whoever controls it, also the goading player's.
- `MustAttack` finds the most over the players that cost nothing. Planeswalkers join there, each with its own cost: with Ghostly Prison at every opponent a goaded creature stays home today; if one of them has a planeswalker, attacking it is free, so the creature must attack something. With Norn's Annex it still stays home.
- `CheckAttackRequirements` looks only at `DefenderPlayerIndex`, the planeswalker's controller: unchanged, it would take an attack on a planeswalker for one on that player.
- `AttackerOption.MustAttack` keeps only players. Add an optional list of planeswalkers beside it. Its first player is then no longer always free: `Suggested` stays one legal, free declaration and names the planeswalker when that is the free one (Play is told to use `Suggested`, `notes/play-goad.md`).
- Slice 2, "no more than one creature can attack": the first limit that creatures share. With two goaded creatures and only the Wanderer free, one must attack her and the other stays home. The best is then found over all creatures together; the comment at `MustAttack` marks the place.
- `UnblockedBy` and "assigns no combat damage" need nothing: an unblocked attacker at a planeswalker triggers as usual.

## Slice 2: the cards (four deck lines: three Slow Samurai, one Vrondiss)
Texts: `relay/engine-card-data-20261127/cards.jsonl`. Rulings: `python3 tools/card_rulings.py "<card>"` (1, 6 and 2, all Wizards').

| # | Card | Passes today in an activated ability | To build |
|---|---|---|---|
| 1 | **The Wandering Emperor**, loyalty 3 | the Samurai token; a +1/+1 counter on a target; first strike on a target | "up to one target"; counter and first strike on the same target; exile a target, here a **tapped** creature, then gain 2 life; loyalty abilities at instant speed in the turn she entered |
| 2 | **The Eternal Wanderer**, loyalty 5 | the Samurai token | "no more than one creature can attack"; exile up to one target artifact or creature and return it at **that player's** next end step; one creature kept for each player, the rest sacrificed |
| 3 | **Banishing Slash** (`ENGINE-2026-12-23-e10-mana-dice-counts.md` row 10) | | up to one target artifact, enchantment or tapped creature; then a token if you control an artifact and an enchantment |
| 4 | **Druid of Purification** (Vrondiss; 0.3.72: left over from the small shapes) | destroying a group together | each player in turn may choose an artifact or enchantment; it asks, waits and leaves as the Wanderer's [−4] does |
| 5 | Myriad may send a token at a planeswalker (Blade of Selves, Hammers of Moradin; 702.116a) | the tokens attack the player | the choice, asked only when that opponent controls a planeswalker |

**Why together:** rows 1 to 3 need "up to one target" and two of them "tapped creature" as a target; neither exists in abilities or spells. Banishing Slash is then nearly free. The Druid shares its questions with the Wanderer: one player after the other, kept until the last answer, then one group. **Drop first:** row 5, then row 4 (to the slice with Crown of Gondor and Leonardo), then row 3. If one planeswalker must go, the Wanderer goes whole, and the Druid with her.

## Magic rules (exact)
**Loyalty**
1. Loyalty on the battlefield is the number of loyalty counters (306.5c); in every other zone the printed number (306.5a). Entering with them is a replacement effect of the card itself (306.5b), so it also holds for a token copy and for a planeswalker that was exiled and returned.
2. A loyalty ability: your main phase, empty stack, your priority, and **no player** has activated a loyalty ability of that permanent this turn (606.3). One count for the permanent, not for each ability; it stays when the controller changes, and a new object starts fresh (400.7).
3. The counters are the cost: they are paid before anyone can respond (606.4). [−N] needs at least N (606.6). With 0 left, the planeswalker is gone before the ability resolves, and the ability still resolves (113.7a).
4. A loyalty ability that adds mana isn't a mana ability (605.1a): it uses the stack and can't be used while paying.
5. 0 loyalty: its owner's graveyard, as a state-based action. Not destroyed, so indestructible doesn't help (704.5i). The legend rule applies as to any legend (306.4).

**Damage**
6. Damage removes that many loyalty counters (120.3c), never more than there are; the damage **dealt** is still the whole amount (lifelink, "that much"). No damage is marked. A permanent that is also a creature gets both results (120.3c, 120.3e).
7. Deathtouch does nothing to a planeswalker that isn't a creature (704.5h). Commander damage counts for players only (903.10a).
8. Damage to a planeswalker isn't damage to its controller: Worship, "to you" shields and "to a player" triggers don't see it. "To a player or planeswalker" does (The Reaver Cleaver, built in E5b, never played). "A permanent an opponent controls" does (Torbran).

**Attacking**
9. Each attacker is declared against a player or one planeswalker an opponent controls (508.1b). The **defending player** is then its controller (508.5): only that player's creatures block, landwalk and "defending player controls" look at them.
10. If the planeswalker leaves, changes controller or stops being a planeswalker, it is removed from combat. The attackers stay attacking, nothing in particular: they can still be blocked, and unblocked they deal no damage (506.4c, 510.1b). The defending player stays who it was (508.5).
11. Trample: what is left goes to the planeswalker, never to the player, however little loyalty it has (702.19f). If the planeswalker is gone, all of it goes to the blockers; blocked with no blocker left, it deals nothing.
12. "Can't attack you unless" doesn't cost anything for an attack on your planeswalker (Ghostly Prison; Dáin, Lord of the Iron Hills). "You or planeswalkers you control" does (Norn's Annex, Sphere of Safety).
13. A trigger on "attacks [a player]" or "you're attacked" doesn't see an attack on a planeswalker (508.3b, 508.3e). "Whenever this attacks" does. A creature put onto the battlefield attacking isn't held by restrictions or costs (508.4c).

**The Wandering Emperor**
14. "Any time you could cast an instant" needs priority, on any player's turn, also in combat, and holds for whoever controls her in the turn she entered. Still one loyalty ability that turn (Wizards 2022-02-18). Exiled and returned, she is new.
15. [−2]: if the target is untapped as it resolves, it is illegal: nothing is exiled and no life is gained (608.2b). [+1] without a target: only the loyalty.

**The Eternal Wanderer**
16. "No more than one creature can attack [her] each combat" is a restriction on the declaration (508.1c). Two is an illegal attack. It is counted for each combat and each Wanderer, and says nothing about attacks on you.
17. [+1]: "that player" is the **owner**. Your own card: this turn's end step, if used in your main phase. An opponent's: their next end step. A token never returns; an Aura on it goes to the graveyard, Equipment stays; the Wanderer may be gone by then; "at the beginning of the end step" abilities of the returned card don't trigger that turn (all Wizards 2023-02-04). A commander its owner moved to the command zone doesn't return (903.9a).
18. [−4]: her ability's controller chooses, for every player, one creature that player controls. No targets: hexproof and ward don't matter (Wizards 2023-02-04). A player with one creature keeps it, unasked. Then all the others are sacrificed at once, each by its controller, to its owner's graveyard. Indestructible doesn't help (701.21a).

**Banishing Slash**
19. Without a target you still get the token if you control both. With a target that has become illegal, nothing happens, no token either. One permanent that is both types is enough (Wizards 2022-02-18). "Then" looks after the destruction.

**Druid of Purification**
20. In turn order from you, each player **may** choose an artifact or enchantment that **you**, the Druid's controller, don't control. The choices are open, and two players may choose the same (101.4b; Wizards 2021-07-23). Not targets: hexproof, shroud and ward say nothing; indestructible does. Then all of them are destroyed together.

## Design, slice 1
**The type.** `CardTypeNames` feeds many tables (filters, tokens, `addTypes`, `except`), and some of them already add "Planeswalker" by hand. Give the card type its own version gate, and refuse it by name where nothing is built for it: tokens with the type, type-changing effects, "becomes". Older schema versions must read as before. A card needs `loyalty`, a whole number of at least 1; X or a counted number is refused by name.

**Entering.** Make 306.5b a self entry of the definition, added at load, not written in the card file and not shown in its text. Then casting, returning, `TokenEntering` and a copy's definition all find it by themselves. `enterWithCounters` knows only +1/+1 counters; Banner of Kinship (left-over slice 3) needs named ones too, so look there first (0.3.72: built, `ReplacementDef.InsteadCount` and the manifest's `counted`; fixed amounts are still +1/+1 only). Loyalty is a named counter (`NamedCounters`, where it is in the list `Ruled`); keep refusing it in ordinary "put a counter" words.

**The cost.** A cost kind `loyalty` with one signed number, always the ability's only cost. It implies the timing and the once a turn, so the card file may not say either. `WhyCannotActivate` checks, cheapest first; `RunActivationPay` pays with `NamedCounters.Changed`, one event for + and −. The count is one `ActivationUse` for the permanent with its own index (as `OfTrigger` has), written when any loyalty ability is activated, taken back by a cancel. `IsManaAbility` is false, and `PlanSources` never plans one.

**Damage.** The applier works from what the event states (I3, I4). `DamageSteps` has a last stage for results (`LifeFloorStage`, 120.4c): state there, after every replacement and redirection, how many loyalty counters go and whether damage is marked. Both fields are left out when unset, so older logs keep their bytes. Every kind of damage goes through `AppendDamage`; combat isn't special.
Then read each reader of "a damaged permanent" as if it could be a planeswalker: `ScopeDamage` "you" (its comment says "their creatures", its code takes every permanent), `MatchesDamageTarget`, `ProtectionEntries`, the watchers.

**The state-based action.** 704.5i in `RunSbaOnce`, from S0 like the others, each object once. **The checks run after every action:** use the types the creature loops already derive; add no walk over the battlefield.

**The attack.** Keep `DefenderPlayerIndex` and what it means, the defending player. Add one optional object id to `AttackAssignment` and `AttackerDecl` for the planeswalker, left out when null. Blocks, landwalk, myriad's "other than defending player", Auron and `DefendingPlayerOf` are then right without a change. What must change is every place that reads it as "who is hit or charged":
- the three emissions in `EmitCombatAttackers` (unblocked, trample with no blocker left, trample's rest). One function says what an attacker is attacking now: a player, a planeswalker, or nothing. With nothing, trample's rest goes to the last blocker.
- `AttackCostTotal`: each cost says whether it covers planeswalkers. New value `youOrPlaneswalkers` beside `you`; `AttackCosts` must price each choice.
- `ValidateAttacker` and `LegalAttackers`; `ApplyLeft` (a player leaves); `TriggerCause` ("attacked [player]").
- `CombatPreview`: `declared` is built from two fields, so an attack on a planeswalker would never match the proposal.

**Leaving combat (506.4).** `RemovedFromCombatEvent` is logged today only when an object leaves the battlefield or its player leaves the game. By reading, not played: **an attacker or blocker whose controller changes stays in combat**, an old fault. Build it once for creatures and planeswalkers: one check in the main loop, before anyone gets priority, only during combat; `IsCombatant` includes an attacked planeswalker. Several readers look only at the declaration's own flag and not at `Combat.RemovedFromCombat`: make it one function.

**Copies.** A token copy of a planeswalker enters with the printed loyalty, never the original's counters (707.2). Test it with the token copies of the slice before (Cadric copies "another legendary permanent").

**Player API** (minor, additive): the loyalty of a permanent and of a card's facts; the loyalty change of an offered ability; for each attacker, which planeswalkers it may attack, with controller and cost, beside `CanAttackPlayerIndices`, **which keeps only players**; for each attacking creature, the planeswalker it attacks, in `PermanentView` and `AttackerInfo`; **the card text of Helm of the Host's token (review of PR 47, R2; do it in this slice):** the rules treat the token as not legendary, but the text shown is the copied card's and still says "Legendary". Add to `PermanentView` an optional `Text`, set only when the permanent's copy drops a supertype (`CopyEntryFor` with `ExceptSupertypes`) and made by `Describe.Card` from its effective definition; left out otherwise, and not computed. Test: Helm on Dáin, the token's text without "Legendary", Dáin's with it, both seats; in the preview, what each planeswalker loses and whether it dies. A program that ignores all this still plays legal games. An answer that names a planeswalker with the wrong player is refused (I15).

## Design, slice 2
- **First, one small thing from the review of slice 1 (0.3.73, R1):** in `RunSbaOnce` the line for 704.5i looks up the definition of **every** permanent on every check, because all of them have 0 loyalty; D107 says they cost nothing. Read the type from the definition the loop fetches anyway (a copy's effective one), or skip it while no card of the game is a planeswalker, as `AnyNoLegendRule` does in `CardDatabase`, and correct D107. No walk may be added for the new limit or the new static either: slice 1 cost about 2%, and the two slices together may cost at most 5% against 0.3.72.
- **Built in slice 1 and used here (0.3.73):** `WhyNotLoyalty` (`EnginePlaneswalkers.cs`) holds the timing, so instant speed joins there. `MustAttack` returns an `AttackDuty` (players and planeswalkers) for one creature alone; the limit joins over all of them, in `LegalAttackers`, `WithAttackRequirements` (`Suggested`) and `CheckAttackRequirements`. `AttackablePlaneswalkers` is built once for a declaration: a planeswalker's limit can be read there. A planeswalker with the keyword flash loads and passes today.
- **Several effects on one target (0.3.72):** Sensei Golden-Tail brought a listed ability whose effects share one target (`EngineLastingGrants.cs`, shape `markGrantBecome`), also longer than two effects. The Emperor's [+1] is the same thing until end of turn. `TryActivated` lets it through by that shape's **name**: make it a property of the shape ("all effects are about one target") and use it for both, instead of a second name.
- **Targets:** `quantity` {upTo, 1} and `state: tapped` in chosen targets of activated abilities and spells, for the selectors above ("artifact, enchantment, or tapped creature" is an `anyOf`). Zero targets is a legal activation (115.6). Tapped is checked again on resolution.
- **Exile in an activated ability** is refused today altogether ("moveZone not implemented"). Build it for a chosen target, alone, with "you gain N life", and with the return.
- **The return:** `ExiledByPreviousEffect` and the exile link exist. `DelayedTrigger.YourStep` waits for its **controller's** step; the player whose step it is must become its own field, because the trigger is still the ability controller's (603.7d-g). An end step that is skipped isn't it.
- **The limit:** a rule static, "no more than N creatures can attack [this / you]", with a number and whom it covers; checked once in the declaration. Eight cards say it (Silent Arbiter, Crawlspace); refuse the forms you don't build. `DeclareAttackersRequest` lists the limits, so that a program needn't guess.
- **Instant speed:** a rule static beside `equipAtInstantSpeed`, with a condition "entered this turn" read from `EnteredTurnNumber`.
- **[−4]:** ask with `ChooseObjectsRequest`, one player's creatures at a time in turn order from the controller, before anything moves; then one group (`OpenGroup("sacrifice")`), as "sacrifice five Treasures" does. A player who leaves while it is asked: ask again from the living (`RecheckEffectChoiceAfterLeave`).
- **Druid:** `ChooseObjectsRequest` for each player in turn, none allowed, kept in the staged state until the last answer; then one destroyed group. A player who leaves is skipped; what they chose stays chosen, unless it left with them.

## Cases to test, beyond the checklist
| Case (slice 1) | Expected |
|---|---|
| +1, then any ability again; the same after a control change; after exile and return | refused; refused; allowed |
| [−N] with exactly N, with N−1; the source gone on resolution | gone first, then the effect; refused; still resolves |
| "−1: Add {R}{R}" while paying for a spell | not offered |
| 5 damage to loyalty 3 with lifelink; two sources at once, 2 and 2, on 3 | gain 5, gone; gone, one check |
| Damage by Warstorm Surge, Sword of Fire and Ice, Dragon Tempest (all "any target") | a planeswalker is offered and loses loyalty |
| Magmaquake for 2, a flier and planeswalkers of two players (owed, O-64) | the flier is untouched, each loses 2 |
| Ossification on a planeswalker (owed, O-66); Banishing Light | exiled; back with printed loyalty |
| Torbran; Worship; You Look Upon the Tarrasque ("you and creatures you control"); protection from a colour | +2; untouched; not prevented; prevented |
| The Reaver Cleaver: trample 5, blocked by a 2/2, at a planeswalker with loyalty 1 | 3 damage to it, 3 Treasures, none to the player |
| The planeswalker is exiled after blocks: unblocked, blocked with trample, blocked with no blocker left | no damage; all to the blocker, lifelink for all of it; none |
| Attackers at you and at your planeswalker, one of each unblocked; first strike removes the planeswalker, then a double striker | each hits its own; no second damage |
| Ghostly Prison; Norn's Annex; both; Sphere of Safety; one attacker at each | only the attack on you costs; both cost; sums right |
| Three players: B's planeswalker attacked; B leaves; C has an untapped creature | only B blocks; no exception; C never blocks |
| Goaded by B: C has a planeswalker; the same with C at a cost; every opponent at a cost and B has a planeswalker | must attack C, not the planeswalker; C if you pay, else anything free; anything free, or a player if you pay |
| Attacker, blocker and planeswalker change controller in combat | out of combat, each |
| Trailblazer's Boots, Auron and Blade of Selves attacking a planeswalker | its controller is the defending player |
| Preview of such an attack, and of blocks against a declared one | legal, same result as played |

| Case (slice 2) | Expected |
|---|---|
| The Emperor cast in an opponent's combat: [−2] on an attacker; a second ability; next turn at instant speed | exiled, 2 life; refused; refused |
| [−2], and the target is untapped in response; [+1] with no target | nothing, no life; loyalty only |
| Two creatures at the Wanderer; one at her and one at you; a second combat | refused; allowed; one more allowed |
| [+1] on your own permanent, an opponent's, a stolen one, a token, a commander; the Wanderer gone; the owner gone | rule 17, each |
| [−4] with players on 0, 1 and 3 creatures, a hexproof one, an indestructible one, a stolen one, a commander | rule 18, each; one event |
| Druid: two players choose the same; one declines; a hexproof and an indestructible one; a player leaves while asked; nothing to choose | rule 20, each; one event; nobody asked |
| Banishing Slash: no target; own artifact destroyed; target untapped in response | rule 19, each |

**Ablations:** the player is hit instead; damage marked instead of loyalty; the count kept for each ability; `you` read as covering planeswalkers; the return at the controller's end step; each fails, named.
**Random games** (counted, never 0 over the 1,000): planeswalkers cast; +, 0 and − used; attacks declared at one; combat and other damage to one; one gone by damage and one by its own cost. Slice 2: a return, a [−4] with a choice. The test player must attack planeswalkers sometimes and respect the limit.

## No card lost, no slowdown
- **No supported card is lost:** the reviewer compares all 4,458 that compiler C13 can compile (0.3.72; more once a newer compiler slice is in), verdicts and texts (`notes/left-over-1-review-probes.cs.txt`, part 3), once as stamped and once with the new version. A different answer is a fault unless the ruling says so.
- **Old games stay the same:** 25 random games without planeswalker cards, on the build before and on this one: same decisions, same log. If a control change in combat (506.4) makes one differ, name it.
- **Speed:** those 25 games on one machine, both builds, three times in turns: at most 5% more time. In CI, `FUZZ-TIME` of the 1,000 games: 0.68 ms per action at 0.3.68 (machines vary by some hundredths). Above 0.75, find the cause before the merge.
- **Where it could slow down:** the state-based check, the offers at every priority, and `LegalAttackers`, which builds a list for each creature: make the planeswalker list once for all of them, and none when there is no planeswalker.

## Code map entries (`docs/CODE_MAP.md`)
`cost removeCounters`, `static attackCost`, `static equipAtInstantSpeed`, `effect enterWithCounters`, `effect damage`, `effect moveZone`, `effect sacrifice`, `trigger dealsDamage`, `keyword trample`, `keyword myriad`. By name: `CardTypeNames`, `TypeSetProblem`, `AppendDamage`, `DamageSteps`, `ApplyDamageDealt`, `RunSbaOnce`, `ApplyAttackers`, `EmitCombatAttackers`, `DefenderPlayerIndex`, `IsCombatant`, `BlockersComplete`, `AttackCostTotal`, `LegalTargetOptions`, `ValidateTarget`, `ExiledByPreviousEffect`, `FireDueDelayed`, `PermanentViewOf`. New code goes in `EnginePlaneswalkers.cs`. `docs/INVARIANTS.md`: whole; most at stake I3, I4, I6, I10, I23, I24.

## Records
The open DSL version (STATUS says which). DECISIONS, engine and PlayerApi: the next free numbers. New open items: battles, "−X", emblems, planeswalker tokens, more loyalty for abilities (606.5). HANDOFF's lines "planeswalkers are not an engine card type yet", O-64 and O-66 close.

## For the Builder project
- **Compiler, in the slice that takes these cards:** Norn's Annex, Sphere of Safety, Baird and Archon of Absolution are compiled as `defender: "you"` today and must say `youOrPlaneswalkers`. Until then an attack on their controller's planeswalker is free. Ghostly Prison, Propaganda, Windborn Muse and Dáin, Lord of the Iron Hills stay `you`. Slice 1 alone gives no deck line; other planeswalkers in the pool can compile from it.
- **Play, at the re-pin:** nothing breaks with old answers, and bots never attack a planeswalker until they are taught to. **But bot v1 blocks badly when a person attacks one:** it rebuilds the declared attacks from `AttackingPlayer` alone (`BotV1Combat.cs`, "names exactly the attacks declared"), the preview then refuses, and the bot takes that for a lost game and blocks with everything it has. By reading, not played. It must copy the new field. The page needs: loyalty on the card, loyalty abilities with their cost, a planeswalker as something to attack, and the Wanderer's limit.

## Readings for the user
None. Every case has a rule number or a Wizards ruling.

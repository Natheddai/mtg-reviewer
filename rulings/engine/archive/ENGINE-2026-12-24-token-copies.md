# Engine ruling: token copies (Helm of the Host, Cadric)

Date: 2026-12-24 · **Builder model: Opus. Reviewer model: Opus** (copy effects, triggers, state-based actions). **This page is also the walkthrough:** "Design" below; no second one and no stop before code. Where the code contradicts it, stop and say so.
Advances: ROADMAP milestone 3. Base: 0.3.69 (`ENGINE-2026-12-24-3b3e5b5-review.md`); every name below was looked up again there and still fits. Tests, random games, process and report: `notes/engine-slice-checklist.md`. Order by the user (12-24): point 5, after the left-over cards.

**In plain terms:** an ability can make a token that is a copy of a creature or another permanent in play. Finishes three deck lines: Helm (Dain, Frodo) and Cadric (Dain). What could go wrong: a copy that keeps what it shouldn't (counters, a borrowed bonus, "legendary"), or a token that stays after it should be sacrificed.
**Why it is general:** 435 cards make token copies, and 397 say "at the beginning of combat". Copying "it", a target, the host or the card itself covers most of the first group.

## Cards
Texts and ids: `relay/engine-card-data-20261127/cards.jsonl`. Rulings: `python3 tools/card_rulings.py "<card>"` (8 and 7, all Wizards').

| # | Card (decks) | Exists | New |
|---|---|---|---|
| 1 | **Helm of the Host** (D, F) | equip | a "beginning of combat on your turn" trigger; a token copy of the equipped creature; "isn't legendary"; the token gains haste with no end |
| 2 | **Cadric, Soul Kindler** (D) | "another nontoken legendary permanent you control enters", "you may pay {1}. If you do" (both probed) | a token copy of "it"; haste; "sacrifice it at the beginning of the next end step"; no legend rule for your tokens |

If one must go, Cadric goes whole. Helm never does.

## Magic rules (exact)
**The copy** (707.2, 111.1-111.3)
1. It has what is printed on the original, or what the original itself copies. Not counters, tapped or untapped, attachments, bonuses, or types, colours and abilities given by other effects.
2. Exceptions are part of what is copied (707.9b): a Clone of Helm's token isn't legendary either. **The gained haste isn't:** that Clone has no haste (Wizards 2018-04-27).
3. "Enters" triggers of the copied card trigger, and "enters with" and "enters tapped" apply (707.5). {X} in the copied cost is 0.
4. The one who makes the token owns and controls it. A copy of a commander is no commander (903.3): no tax, no commander damage, no command zone.
5. A creature card with an Adventure is copied as the creature.

**Helm**
6. It triggers at each beginning of combat on its controller's turn, also in an extra combat. The token can attack in that same combat.
7. Which creature: the one equipped **as the ability resolves**. Helm in play and nothing equipped: no token. Helm gone: the creature it was last on; if that has left too, as it last existed (608.2h, 111.12).

**Cadric**
8. You pay once, as it resolves. You may still pay when the permanent has left, changed controller or stopped being legendary; if it left, it is copied as it last existed.
9. A token entering never triggers it, so it makes no chain. Any permanent counts: an Equipment, too.
10. The sacrifice is a delayed trigger (603.7) of the ability's controller. **"Next end step":** when the token is made during an end step, that is the next turn's (Mithril Coat has flash, so this happens). The token gone, or no longer yours: nothing (603.7c, 701.21a). Cadric gone: it still happens.
11. **Legend rule** (704.5j): your tokens are left out altogether. One legendary card and any number of tokens with its name: nothing happens. Two legendary cards and a token: the rule looks at the two cards only. "You" is Cadric's controller. When Cadric leaves, the tokens count again at the next check.

## Design (the walkthrough)
**One way to make a token copy.** The code is there twice, in `ResolveTop` (`CopyPermanent when !def.IsCreature`) and in `FinishMyriad`. Make one helper and have the two old places and the new effect call it: snapshot, `TokenEntering`, `TokenCreatedEvent`, `CopiedEvent`, static and replacement entries, `DetectTokenEntryTriggers`, `WatchCreated`. That order stays. The logs of the two old users stay byte for byte. Tokens stay a sink (I19).

**What is copied.** `EffectHooks.CopySnapshot` follows a chain of copies already. Two gaps:
- **A source that has left.** `LastKnownInfo.DefinitionId` is the printed card, so a Clone that has gone would be copied as Clone. Keep the copy (definition and exceptions) in the last known information, only for an object that was a copy, as D100 did for colours, so other logs don't change.
- **Not legendary.** `CopyEntry` and `CopyIntent` know keywords and types only. Add supertypes, unioned along the chain like the other two, and drop them in `TryEffectiveDef`. Every rule that asks "legendary" already reads that function. A Clone's entry carries the exceptions as three loose values through `MoveZone`; carry the record, or the new one gets lost there.

**The effect.** `copyPermanent`, now in triggered lists, copies one of: the equipped creature (`relation: host`), the trigger's object, the source itself; the chosen target stays. It takes `except.supertypes`. The haste and the sacrifice belong to **this** token, and Cadric's list would be four effects long where three are allowed: put both on the same node (keywords gained with no end; sacrifice or exile at the next end step), and record the names in the contract. No upper limit is raised.
- Haste: one layer-6 effect on that token, `indefinite`, origin `resolution`, created right after the token. Never written into the copy.
- Sacrifice: a `DelayedTrigger` that names the token's id. "Next end step" is worked out as `ZoneReturnWords.MovedByPreviousEffect` does it; use that, don't write it again. At resolution read the derived controller (I23).

**The host.** `EquippedCreatureNow` (`EngineCastChoices.cs`) answers rule 7 but gives nothing when the creature has left as well; only then use its last known information. A new method that reads the log goes into `Test_PS15_LogReaders_Listed`.

**Beginning of combat.** One more event in `FireStepTriggers`, with the scope the upkeep has ("your turn", "each"). The step already exists and gives priority; `ExtraCombats` already comes back to it. Attackers are declared after it, so haste is in time. The preview starts later and needs nothing.

**The legend rule.** A rule static with an `affected` selector ("tokens you control"; the same static then says "permanents you control" for Mirror Box). It is read from the state before the batch, once per permanent, before the groups are formed: a permanent it matches is in no group. Which duplicate stays is still the oldest one (O-9); that is not part of this slice.

**Limits, to be recorded by name:** choices "as it enters" are still not asked for a token (O-47), and a copy that would enter as an Aura isn't made. No permanent in the four decks that these two can copy has either. If the pause turns out to be small, ask; otherwise leave it. A token copy of Banner of Kinship (not legendary, so not Cadric's) has no type and no counters for the same reason.

## Cases to test, beyond the checklist
| Case | Expected |
|---|---|
| Helm on a legendary creature with a +1/+1 counter, a bonus and another Equipment | a printed, nonlegendary token with haste; both stay |
| Helm on a Clone; a Clone of Helm's token | copies what the Clone copies; not legendary, no haste |
| Helm moved in response; Helm destroyed; Helm and the creature gone; the creature alone gone | new host; old host; its last existence; no token |
| Helm on your commander; two combats in one turn | the token is no commander; a token each |
| Helm on the opponent's turn | no trigger |
| Cadric: the entering permanent is bounced, stolen, or was a Clone of a legend, before you pay | still copied, as it last existed |
| Cadric with Embercleave, Bofur (Adventure), Mithril Coat at the end step | the copy's own "enters" trigger works; the creature only; sacrificed a turn later |
| The token was stolen, or bounced, before the end step; Cadric left | nothing; nothing; still sacrificed |
| Helm on Depala (legendary); Konda's Banner on the token | the token isn't legendary: the Banner may target it and stays where it was; two Depalas give each other +1/+1 |
| Cadric copies Konda's Banner (legendary) | the token enters attached to nothing, keeps "only to a legendary creature", and stays beside the first; both equipped: the bonuses add up |
| Two legendary cards of one name and a token, with Cadric; then without him | one card goes, the token stays; the tokens count again |
| Your Cadric, an opponent's two legendary tokens of one name | the rule applies to them |
| Ablations | counters copied; haste copied; "legendary" kept; "next end step" always this turn; tokens in the legend groups: each fails, named |

**What an ordering question says (0.3.68):** hand the ability over in `QueueTrigger`, and give the delayed sacrifice a text of its own ("Sacrifice [the token]", set off by the end step); otherwise two of them show the whole card (`EngineOrderItems.cs`).
**Trap:** a new target word changes how older cards are read (left-over ruling, "What the ways to pay left"). The reviewer compares all supported cards: `notes/left-over-1-review-probes.cs.txt`, part 3.

## Records
DSL v0.45, open unless STATUS says the compiler took it (then v0.46); look again just before the push. **No existing schema file changes once it is frozen:** v0.44 is. DECISIONS, engine and PlayerApi: the next free numbers. Play's bots get no new kind of question.

## Readings for the user
None. Every case has a rule number or a Wizards ruling.

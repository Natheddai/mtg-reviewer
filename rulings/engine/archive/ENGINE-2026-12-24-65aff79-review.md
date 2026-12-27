# Review: engine PR 41, Auras (head `65aff79`)

**Verdict: approved and merged** (`97d4415`). Date: 2026-12-24. Reviewer: Opus, one fresh session (Duet), which did not build it. Ruling: `ENGINE-2026-12-24-auras.md`, walkthrough `notes/aura-walkthrough.md`. Engine 0.3.64, DSL v0.43 (still open), D98 (D24 retired), O-1 and O-10 closed, O-66 new, PlayerApi 1.20.0.
CI at the head, all green, its first full run: 1,654 tests (1,644 in `suite`, 10 in `surface`), 1,000 random games in four jobs with every floor met, `dist-check`, `lint`. `suite` took 25 minutes against 17 for convoke: a slower machine, not this slice (every long older test took about 1.4 times as long, and the new tests take under 15 seconds) (https://github.com/Natheddai/mtg-engine/actions/runs/51620588025).

**In plain terms:** the engine can cast an enchantment onto a creature or land, keeps it there, puts it in the graveyard when what it enchants is gone, and asks the owner where an Aura goes when it comes back without being cast. Ethereal Armor, All That Glitters and Ossification (all Frodo) are new. They count in the deck line after the next compiler slice that uses DSL v0.43.
**Not built:** card 4, Konda's Banner (Slow Samurai). It stays on the same ruling with no new plan; the Builder project decides when it comes.

## Checked
- The whole `src/MtgEngine` diff against the ruling's steps 0 to 4, its table of required tests, the walkthrough, `docs/INVARIANTS.md` and the CR; all new tests; D98, I20 and `PLAYER_API.md` §4o. The three card files against the stored card texts and every Wizards ruling on them. Every row of the table is tested; what is shown only on a prepared state is below.
- **Where an Aura goes when it comes back** (`Auras.Entry`): right. It is asked last, of the player it enters under, on the state before the event; with nothing to enchant nothing at all is logged (303.4f-g).
- **`ResumeAfterLeave`:** right, and older cards don't notice. Answers are dropped only where the 616.1 order is asked again, so only a card with two entry questions can be asked twice; no shipped card has two.
- **`InTurnOrder`** (all returning permanents, not only Auras): right (101.4, 613.7m). Played here with creatures of two owners behind two Banishing Lights: back in turn order, each trigger once.
- **Step 0, what is taken back:** right. Only when a chosen source made less mana than it was chosen for, or somebody left during this payment; anything else still throws. It is checked before anything is paid, for a cast, an activation (off the stack, not counted, its triggers gone) and an attack (attackers untapped, declared again); a payment on resolution counts as not paid. The mana made stays (734.1).
- **Prepared state only:** the ruling allows it for Ossification's land. It is also all that can be done for an Aura that changes controller: `check-card` refuses every "gain control" of anything but a creature. The slice that adds one owes that test, and Ossification's (O-66).
- **Two ablations made in the code** (no protection check; the reversed activation keeps its triggers): their tests fail, and no others.
- **Older cards play as before.** 124 random games, seeds 0 to 63 and 640 to 699: all byte for byte the same on 0.3.63 and 0.3.64, except the 7 that now have the Aura deck.
- **All 4,290 cards** that compiler `7a002ab` counts as supported, through `check-card` 0.3.63 and 0.3.64: the same verdict and reason for every one.
- **Cases the slice had no test for,** played here and right: "when enchanted creature dies", also when both die at once; an Aura on an Aura and on an Equipment that moves; a targeted ability the Aura gives away; "enchant creature an opponent controls" when you take the creature; the Aura's or the creature's player leaves; Copy Enchantment's shape copying an Aura (asked what it enchants; the graveyard when there is nothing). 170 Aura games beyond the 1,000: no error.

## Speed
No slowdown. Seeds 14 to 28, the same 29,165 actions, run alone, twice each: 0.3.63 0.57 ms per action, 0.3.64 0.56. The target is 0.66.

## Findings, none blocking
| # | Finding | Supported card? | Goes to |
|---|---|---|---|
| 1 | **A permanent that enters as a copy doesn't get the copied static abilities.** Masterwork of Ingenuity copying a +2/+0 Equipment can be equipped, but the creature stays 2/2. Old, not from this slice: 0.3.63 does the same. The code for copied replacement abilities has the same fault. Token copies are right | **Yes: Masterwork of Ingenuity (Dain).** Also Clone, Stunt Double, Sculpting Steel, Copy Enchantment, Jwari Shapeshifter outside the decks | play from exile, step 0; failing tests ready, a two-line fix tried |
| 2 | **The random-game floor "Auras asked for on return" holds by luck:** 2 times in the 62 Aura games, 1 time in 170 further ones. It can't fail on this code, since the seeds are fixed, but any later change to those games may miss it with nothing wrong. More copies of the cards or 40 life don't help | no | the same step 0: set the situation up |
| 3 | `check-card` fails a legal Aura when its test board has nothing it can enchant ("creature an opponent controls", "nonbasic land") | none in the four decks; about 7 legal cards | the same, if there is room |

The tests are in `notes/auras-review-probes.cs.txt`.

## The report's Magic scenarios
All three are right.
1. An Aura given back by Banishing Light may go on an opponent's hexproof creature, and must go on something if anything is legal (303.4f; rulings 2025-07-25, 2020-08-07).
2. Two Lights that leave together: the Aura can't go on the creature that comes back with it; one after the other, it can (610.3d; ruling 2020-11-10).
3. The Plains under Ossification is destroyed: Ossification goes to the graveyard and the creature returns under its owner's control (704.5m, 610.3c).

## Generality
`enchant` takes any permanent, so by text search about 1,170 of the 1,245 legal Aura faces have an enchant line it can hold (their other abilities are another matter). Left out by name: enchant player or opponent (50), a card in a graveyard (3), bestow, Aura tokens, copies of Aura spells. "Enchanted creature" is the same data as "equipped creature", so everything built for Equipment works on Auras.

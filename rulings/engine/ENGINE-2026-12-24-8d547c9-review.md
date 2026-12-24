# Review: engine PR 38, modes on spells and abilities, and gift a card (head `8d547c9`)

**Verdict: approved and merged** (`cc9b93a`). Date: 2026-12-24. Reviewer: Opus, one fresh session (Duet), which did not build it. Ruling: `ENGINE-2026-12-24-modes-cast-choices.md`, walkthrough `ENGINE-2026-12-24-modes-walkthrough.md`. Engine 0.3.61, DSL v0.43 (new, open), D95, INT-60 to INT-62, PlayerApi 1.17.0.
CI at the head, all green: 1,545 tests (1,535 in `suite`, 10 in `surface`), 1,000 random games in four jobs, `dist-check`, `lint` (https://github.com/Natheddai/mtg-engine/actions/runs/51578574299). The games ran on the code after the move to v0.43, so the builder's earlier local run no longer matters. `suite` took 24 minutes (ward: 16); one run doesn't show whether that is the code or the machine, so look at it again with {X} (target: under 20).

**In plain terms:** the engine can now play "Choose one", and "gift a card". Return to Nature and You Look Upon the Tarrasque (Vrondiss), Umezawa's Jitte and Dawn's Truce (Frodo) are new. They count in the deck line after the next compiler slice that uses DSL v0.43.
**Not built:** Winds of Abandon (Frodo, Slow Samurai) and Prismatic Strands (Frodo), rows 4 and 6. They stay a short slice from the same ruling and walkthrough; the Builder project decides when it comes.

## Checked
- The whole `src/MtgEngine` diff against the ruling, the walkthrough, `docs/INVARIANTS.md` and the CR; all 26 tests in `ModesTests`; every rewritten test; D95, the three INT entries, `PLAYER_API.md`, `COMPILER_README.md`.
- The four card files against the stored card texts, and against every Wizards ruling on them (Umezawa's Jitte 2005-02-01, Dawn's Truce 2024-07-26; the other two have none).
- **The points the report raised:**
  1. *`ResolveSpellParts`:* right. Each target is judged by its own mode, and the spell does nothing only if it has targets and all are illegal (608.2b).
  2. *Copies:* right; both places that make a copy go through `CopiedChoices`. One gap when a player leaves: finding 1.
  3. *`RecheckChoicesAfterLeave`:* right as played here, but no test pins it: finding 2.
  4. *`SourcePasses` for every damage replacement:* right (609.7). It reads the filter from the card's definition, so entries made by an ability have none and pass, as before.
  5. *The greedy note (D78), widened to "no attacker needs two":* **holds.** In this engine a creature blocks one attacker, and the only limits on a block are the pair itself (`CanBlock`) and an attacker's minimum. With every minimum at one, each blocker obeys one requirement on its own, whatever the others do, so taking them one by one finds the maximum. Eight boards with two such attackers gave the same number both ways. Whoever adds "can't be blocked by more than one creature", or a creature that blocks two, must look at this again.
  6. *Player hexproof:* read at the offer, the answer and the recheck, for spells, abilities and triggers alike.
- **What the builder didn't play:** a second combat phase, played here: every creature still able must block again. A cost to block doesn't exist in the engine, so there is nothing to play; whoever adds one follows 509.1c (it never has to be paid).
- Played here as well: the Jitte moved and then destroyed with two abilities waiting; the Tarrasque's second mode cast on somebody else's attacker (the caster doesn't have to block, the caster's opponents do).
- Faults put into the code: hexproof not read on resolution, the Jitte's last creature not remembered: one test fails for each, as it should. The leave check taken out: **no test fails** (finding 2).

## DSL, and cards the compiler ships
- `card-dsl.v0.42.json` is byte for byte what 0.3.60 shipped, in `contract/` and in `src/schema/`. All additions are v0.43, refused at 0.42 by the loader and the manifest oracle.
- Two checks are stricter for v0.42 files too, as ruled: unknown or misplaced fields in a replacement ability, and a prevention's source filter. **No card the compiler ships changes.** All 4,281 cards that compiler `8e6059a` compiles were run through `check-card` 0.3.60 and 0.3.61, stamped 0.42: the same verdict and the same reason for every one, and the same for the four published decks. 276 of their abilities are replacements; one has a source filter (Torbran), and it was read before too. Cards that C10 adds weren't out yet; its own checker run covers them.

## Findings, none blocking
| # | Finding | Supported card? | Goes to |
|---|---|---|---|
| 1 | A spell with **two targeted modes** is copied, and its copy may get new targets. While the first mode is asked, the player with the only targets for it leaves: the copy is made at once with all its old targets, and the second mode is never asked (707.10c) | none: no such card is built, and Klauth's Will has one targeted mode | the {X} ruling; failing test ready |
| 2 | No test pins `RecheckChoicesAfterLeave`: taken out, all of `ModesTests` and `LeaveTests` still pass, because they check that the game goes on, not what is asked. The code is right | none is wrong | the same; test ready |
| 3 | A player leaves while you choose the way to pay for a modal spell: a mode without a target left stays chosen, and its target question has no options. You can cancel, so nothing sticks; spells without modes do the same | none has both | nothing to do now |
| 4 | "Prevent all combat damage to you and creatures you control" is stored with "combat" fixed, and without a colour. The walkthrough wanted both open | the card is right | row 6 (Prismatic Strands) needs them open |

The tests are in `notes/modes-review-probes.cs.txt`.

## The report's Magic scenarios
All three are right.
1. The Jitte is destroyed while its +2/+2 waits: the creature it was last on gets it (ruling 2005-02-01).
2. Dawn's Truce with the gift, against Murder: the opponent draws first, then Murder has no legal target (608.2b, 702.11b, 702.174j).
3. The Tarrasque's creature has menace and there is one creature able to block: it doesn't have to (509.1b-c).

## Generality
Modes and gift are the general rule: a mode is what it would be as a whole spell, any number may be chosen, and copies, pauses and leaving players are handled for all. Narrower: a modal ability chooses exactly one, and modal triggers are refused (both named in D95). Four effect patterns are taken only in the exact wording of these cards (you and your permanents gain hexproof; prevent combat damage to you and yours; pump and all must block; the equipped creature gets +N/+N). What runs them is general; the general form is to take each effect freely in a list, when the next card needs it.

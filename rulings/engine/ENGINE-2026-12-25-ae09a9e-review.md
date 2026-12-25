# Review: engine PR 54, what a leaving player controls, the monarch, finality counters, sneak (head `74a779f`)

**Verdict: approved and merged** (`f9898b8`), after one fix round (first reviewed at `ae09a9e`). Date: 2026-12-25. Reviewer: Opus, one session (Duet), which did not build it. Ruling: `ENGINE-2026-12-25-monarch-sneak.md`, rows 0 to 4; row 5 (myriad at a planeswalker) left out first, as the ruling says (O-81). Engine 0.3.77, **DSL v0.47** (new, open; v0.46 frozen as 0.3.76 shipped it), D111 to D114, PlayerApi **1.32.0**.
CI, all jobs green on the head, the 1,000 random games included: https://github.com/Natheddai/mtg-engine/actions/runs/51847071034.

**In plain terms:** Crown of Gondor and Leonardo, Sewer Samurai (Slow Samurai) work whole. A card that a leaving player had stolen is now exiled.

## Checked
- The whole `src/MtgEngine` diff against the ruling, the CR (122.1h, 506.3, 508.4, 510.4, 601.2, 601.3, 603.4, 616.1, 702.190, 726, 800.4a, 800.4c) and the Wizards rulings of 2023-06-16 and 2026-01-27; the new tests; both texts against the card data: the same words.
- **Sneak timing** (the builder's first worry): right. Only in the active player's own declare blockers step, with an attacker that was never blocked, is still in combat and is controlled by that player. Priority comes only after the blocks.
- **What Leonardo attacks** (the second): right. The attack is noted before the creature leaves. A player who left, a planeswalker that is gone, or one the attacking player has taken: he enters tapped and doesn't attack. One that another opponent has taken: he attacks it.
- **Finality** (the third): right. It is made up for the move from the live counter, takes part in the choice of order (616.1), and stays when abilities are lost.
- **The monarch:** two triggers without a source, the draw for whoever was the monarch as it triggered; "its controller" read on resolution. When the monarch leaves, the active player, or the next one in turn order.
- **Row 0:** the exile comes straight after the player leaves, in one move for all; what a third player controls stays until that effect ends.
- **Played with the bots:** Play 0.7.0, eight copies of each card in the Slow Samurai deck, 15 games: none broke, no answer refused, every replay matched.
- **No supported card lost:** the builder's comparison of all 4,451 on the final code, stamped v0.45, v0.46 and v0.47.
- **Speed:** as 0.3.76; memory 0.5% more, the plan's limit.

## Fixed before the merge
| # | Finding | Fix, checked |
|---|---|---|
| F1 | The new words were in v0.46, which compiler C14 takes as 0.3.76 shipped it: two formats with one name | they are v0.47; the v0.46 files are byte for byte those of `6a98e2c`; a test has each new word refused under v0.46 |
| F2 | No test for a planeswalker that went over to the attacking player (the code was right) | added; fails when the rule is taken out |
| F3 | The suite was red, 4 of 1,930: a new test left a test setting at `null`, and later tests stopped at a "you may". It passed for the builder because the tests ran in parts | the old value is put back; the suite is green in one process |

`CombatCards.LoadsAndSays` now reads the version from the card file and checks the version before it: a stricter test for older files, not a looser one.

## Carried
- `Uncast`: a copy of a creature spell cast through Leonardo gets no finality counter (707.10). Nothing copies creature spells yet, so no test reaches it. The next slice that copies spells (Strionic Resonator, Wyll's Reversal) says whether it can.
- For every builder: run the suite once in **one** process before the push. Parts hide what one test leaves behind.

## The report's Magic scenarios
All three are right.

## For the compiler (Builder)
- **C14 stays on 0.3.76 and v0.46.** The slice after it pins 0.3.77 with v0.47 for these two cards.
- Forms: `COMPILER_README.md`, "Engine 0.3.77"; `shapes` `monarch-crown-of-gondor` and `sneak-leonardo-sewer-samurai` are whole cards to compare with. `castFromGraveyard` is accepted in one form only: during your turn, with the finality counter.

## For Play
`notes/play-sneak.md`. Nothing must change before the cards are in a deck; the page needs the monarch and the words for sneak.

## Next
**Slice 9:** `ENGINE-2026-12-25-slow-boards.md`: the slow big boards and Mask of Memory. Smaller than a normal slice: the cause is found and a trial ends game 9757 in 7 minutes.
No Magic question for the user.

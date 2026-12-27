# Review: engine PR 49, small cards slice B (head `0df87b6`)

**Verdict: approved and merged** (`2c2bfd6`), nothing to fix. Date: 2026-12-25. Reviewer: Opus, one fresh session (Duet), which did not build it. Ruling: `ENGINE-2026-12-24-small-shapes.md`, slice B. Engine 0.3.72, **DSL v0.46** (still open), D106, PlayerApi **1.27.0**, O-76 new.
CI, all jobs green on the head, the 1,000 random games included (every floor reached): https://github.com/Natheddai/mtg-engine/actions/runs/51723945314.

**In plain terms:** Taurean Mauler, Rhythm of the Wild (both Vrondiss) and Sensei Golden-Tail (Slow Samurai) play by the rules. Druid of Purification wasn't built, as the ruling allows; it is now in slice 2 of the planeswalker ruling. Today's Play can use all three cards without a change.

## Checked
- The whole `src/MtgEngine` diff against the ruling, the CR (101.2, 205.1b, 400.7, 604.3, 611.2, 613.3, 614.12, 616.1, 701.6a, 702.45, 702.73a, 702.136) and the twelve Wizards rulings on the three cards; the new tests; D106. Name, cost, types, size and text of the three card files equal the stored card data.
- **Creature types:** every place in the engine that compares subtypes was searched for. All that ask for a creature type go through `Changeling`; the others ask for Equipment, Aura, Saga or a land type, which changeling never is.
- **Played besides the builder's tests, all right:**
  - Two creatures, one with riot of its own, exiled and returned together under Rhythm: the first is asked once, the other twice, and each keeps its own answers.
  - Fervent Denial cast with flashback at a creature spell under Rhythm: the creature stays, and Fervent Denial is still exiled.
  - Sensei at an opponent's creature with ward: ward asks once, not three times. Not paid: no counter, no Samurai.
  - A stolen creature (no end) dies: "whenever a creature you control dies" still sees it as yours, although the effect is now cleaned up as it leaves.
- **The clean-up of lasting effects takes nothing from an older card.** It drops only an effect with no end whose creatures have **all** left. Triggers that look back read the state before the move. None of the 4,458 supported cards makes such an effect; of the cards ready in the engine, only Helm of the Host does (its token "gains haste").
- **No supported card lost.** All 4,458 cards the compiler can compile, plus the 218 it lists as not runnable (4,988 results with their tokens): 0.3.71 against 0.3.72, stamped v0.45, and against 0.3.72 stamped v0.46. No answer and no reason differs. **Card texts:** none of the 4,458 differs.
- **No slowdown.** Processor time, both builds side by side, the starting order changed each time: 12 pinned runs of the same games, one core each, gave 120.4 s here and 123.4 s before. Six earlier runs that weren't pinned gave 3% more here (133.9 s and 130.1 s), within their own scatter. CI's 1,000 games: 0.56 ms per action (0.73 at 0.3.71, by machine).
- **Format.** No compiler pin has taken v0.46: compiler `main` pins 0.3.69 (v0.45), and it has no open pull request. So adding to v0.46 is right. Everything that loaded with 0.3.71's v0.46 still does.

## Findings (none blocks)
| # | Finding | Real play? | Goes to |
|---|---|---|---|
| R1 | "Several effects on one target" in an activated ability is let through by the **name** of Sensei's shape (`TryActivated`), and bushido is the only ability it can give for good. A special case shaped by one card; the general form is a property of the listed shape | no | planeswalker ruling, slice 2: The Wandering Emperor's [+1] needs the same |
| R2 | Two of the ruling's cases have no test, because no card in the engine can make them: Rhythm leaving just as a creature enters, and a creature that can't have counters. Right to leave out | no | whoever builds the first such card |

Limits as the builder says them, all allowed by the ruling: changeling and riot only on a card itself or, for riot, from a card like Rhythm; riot for tokens and "this spell can't be countered" are refused by name.

## The report's Magic scenarios
All three are right.

## For the compiler (Builder)
- **Next slice: pin the newest engine in `relay/` when it starts, now 0.3.72 with v0.46.** It holds all of 0.3.70 and 0.3.71, so one pin brings eight cards: Helm of the Host, Cadric, Dáin Ironfoot, Dwarven Vigilantes, Glóin, Taurean Mauler, Rhythm of the Wild, Sensei Golden-Tail. Pinning it freezes v0.46; say so in STATUS.
- Forms: `COMPILER_README.md`, "Engine 0.3.72". Riot from Rhythm must say `"token": false`; without it the card is refused.

## For Play
Played with play 0.6.0 on engine 0.3.72, Vrondiss decks with extra copies of Rhythm and Mauler, six games for each of random-1, random-2 and bot-v1: every game ended normally and replayed, with no refused answer.
- **Nothing must change.** The new question is `EntryChoiceRequest` with `EntryKind` `riot`, two `Options` (`+1/+1 counter`, `haste`) and no "none". The random bots pick one by chance. **bot-v1 always takes the counter**, the first option. By reading: the page already shows the question's sentence and one button for each option.
- **Worth doing at the re-pin, not needed:**
  1. bot-v1: take `haste` when it is its own main phase before combat and the creature could attack a player with no untapped creature able to block it; else the counter. With two riots, the second answer is the counter.
  2. The page prints the subtype `every creature type` as it is. In the list of creature types, a changeling of yours marks none as yours. Fine as it is.
- Glóin still needs `notes/play-goad.md` first.

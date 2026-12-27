# Review: engine PR 51, the first planeswalker cards (head `c1c47e7`)

**Verdict: approved and merged** (`58cec4c`), nothing to fix first. Date: 2026-12-25. Reviewer: Opus, one fresh session (Duet), which did not build it. Ruling: `ENGINE-2026-12-24-planeswalkers.md`, slice 2. Engine 0.3.74, **DSL v0.46** (still open), D108, PlayerApi **1.29.0**, O-78 new.
CI, all jobs green on the head, the 1,000 random games included (0.67 ms per action, limit 0.75): https://github.com/Natheddai/mtg-engine/actions/runs/51751655205.

**In plain terms:** The Wandering Emperor, The Eternal Wanderer and Banishing Slash (Slow Samurai) and Druid of Purification (Vrondiss) work whole. The time the planeswalker rule cost is won back, and more. Left out, as the plan allows: a myriad token can't be sent at a planeswalker.

## Checked
- The whole `src/MtgEngine` diff against the ruling, the CR (101.4b, 115.6, 400.7, 508.1c, 508.1d, 603.7, 606.3, 608.2b, 701.15b, 701.21a, 800.4a, 903.9a) and the Wizards rulings; the new tests; the four texts against the card data: the same words.
- **Goad with the Wanderer's limit** (the builder's first worry): right. The free places are counted over all goaded creatures; none can obey more than one requirement without paying, and any attack obeys one, so "at least that many attack" is the whole rule. The case with every combination is tested.
- **Played besides the builder's tests, all right:** an Emperor stolen in the turn she entered works at instant speed for the thief, and still only once; −2 against ward and against protection from white; the preview refuses two attackers at the Wanderer with the same reason as the game; an untapped artifact creature is a legal target for Banishing Slash and stays one.
- **No supported card lost.** All 4,451 cards of `compiler-card-status-8bfadfb` (4,763 results with their tokens), 0.3.73 against 0.3.74, stamped v0.45 and v0.46: no answer, no reason and no text differs.
- **Format.** No compiler pin has taken v0.46: compiler `main` pins 0.3.69 (v0.45) and has no open pull request; Play's open PR 22 uses decks in v0.45. v0.45 is byte-identical. So adding to v0.46 is right.

## Speed: won back
12 games, three builds in one process, game by game in turns, 100 comparisons, fully compiled code: **about 6% less processor time than 0.3.72** (95%: 0.5 to 13% less) and about 10% less than 0.3.73. The machine is noisy, so take the direction, not the number. **Memory allocated is exact:** 0.3.73 used 2.1% more than 0.3.72, 0.3.74 uses 10.6% less. It holds with a planeswalker in the card pool too (tried with that shortcut taken out: the same). The whole gain is from "is this a creature" no longer building lists.
CI's 1,000 games took longer than for 0.3.73 (0.67 against 0.60 ms per action) on another machine and with other games in it; the comparison above is the one to go by.

## Findings (none blocks)
| # | Finding | Real play? | Goes to |
|---|---|---|---|
| R1 | The Wanderer's −4: a creature chosen for one player goes back to its owner when that player leaves the game in the middle of the questions; the owner then counts as answered, isn't asked about, and keeps only that creature | only when somebody concedes at that very moment with a stolen creature | slice 6, step 0, a few lines; the failing test: `notes/planeswalker-cards-review-probes.cs.txt` |

Generality: the six effect lists are whole shapes with free numbers, types and token values, as D93 allows until the schema review; the attack limit takes any number but only "this planeswalker" (seven other cards say it of players or everybody; refused by name).

## The report's Magic scenarios
All three are right.

## For the compiler (Builder)
- **Pin 0.3.74 with v0.46** in the next slice (it holds 0.3.70 to 0.3.73): the eight cards already waiting and these four. Pinning it freezes v0.46; say so in STATUS.
- Forms: `COMPILER_README.md`, "Engine 0.3.74"; the four shape files are whole cards to compare with.
- As before: Norn's Annex, Sphere of Safety, Baird and Archon of Absolution must say `defender: "youOrPlaneswalkers"`. It matters now: with this pin a deck has planeswalkers.

## For Play
`notes/play-planeswalkers.md`. Today's Play survives these cards but plays them badly.

## Next
- **Slice 6:** `ENGINE-2026-12-25-classes-dice-sagas.md`. Three cards, one build session, a full one; Summon: Yojimbo drops first.
- **Myriad at a planeswalker** (702.116a; Blade of Selves, Hammers of Moradin) goes to slice 8, with Leonardo: sneak also puts a creature in attacking a planeswalker (702.190b), the same choice in the same place.
No Magic question for the user.

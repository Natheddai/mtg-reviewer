# Engine review: screen facts, and chains of "instead" (0.3.89, PR 70)

Verdict: approve. Head `21f6c34` (code `d2c6c81`), merged as `4de6650`. Rulings: `ENGINE-2026-12-31-screen-facts.md`, `ENGINE-2026-12-31-instead-chains.md`. **O-87 is closed. O-88 is new and open.**

## Checked
- CI green on the head (suite, surface, four game shards, dist-check, lint); no new warnings. The whole `src` diff and the new tests, read.
- **Total mana, against every order played out:** about 15,000 boards of my own, each with one of the 613 supported cards that make mana, two others and a Signet, a dual land or Sol Ring; taps, low life and summoning sickness mixed in. Another 1,200 boards of three sources with a cost of their own and a land. Every total exact but one (finding 3), no colour too low, and nothing said "at least". One card needs an X the check can't answer (Crucible of the Spirit Dragon).
- **The lands the builder left out:** Foreboding Ruins, Fortified Village, Game Trail, Choked Estuary, Port Town and the five Snarls: tapped and untapped, right for each.
- **Nothing hidden:** on those boards an opponent's hand and library were swapped for other cards 45,000 times. The view never changed.
- **Hits everything:** every spell, mode, trigger and ability of the 4,528 supported cards, and of the 5,033 of the next compiler build, read beside its text. Flagged: 5, then 33 cards. All are right but for finding 2. Not flagged: "without flying", "nonartifact", "each other creature you control", one creature kept each.
- **O-87:** the three causes are mended as planned, and nothing is run twice: what was staged runs first, and the staged tail is then only in `TailRemainder`. More than the report: 5 life doublers (3 becomes 96), 4 draw doublers (16), 3 draw doublers inside "3 damage to each player" (16, and 3 damage to each other player once).
- **Three ablations of my own** (the outer loop's rest dropped at a second pause; the last life may be paid; "all other creatures" counts its controller): each fails tests by name.
- **Same games:** seeds 1000 to 1059, which the builder didn't run, give the same log bytes on 0.3.88 and 0.3.89.
- **No card lost:** the 5,033 cards (5,382 results with their tokens) through `check-card` on both versions: the same result and reason for each.
- **Speed:** 3,000 Treasures, a round of turns: 2.25 and 1.94 s before, 2.36 and 1.97 s now; slowest view 0.06 s.
- `dist/` player and checker folders: every SHA256 matches.

## Findings, none blocks
They go in the first commit of the next engine slice. None changes a game, and no screen reads them yet.
1. **A colour can read too high** when a source is paid for with mana: Plateau and Boros Signet say "white 2", and only one white can be made. The total is right. In about 4 of 10 boards with such sources. The ruling counts each source under each of its colours, so the numbers are as ordered, but `PLAYER_API.md` and the report call them exact. Say "up to".
2. **"All creatures get -2/-0"** is told as hitting all creatures. Nothing is lost by it, so it shouldn't stop "Skip until my turn". Count it only when toughness goes down.
3. **Mana abilities that also gain life** (Pristine Talisman) can pay for one that costs life. At 1 life the total is then one too low, without "at least".

## O-88, open (older than this slice)
Life from lifelink is part of the damage, so an effect that changes life gain doesn't see it: with Boon Reflection, 3 lifelink damage gives 3 life and should give 6 (120.3f, 120.4c, 119.10). **No card that replaces life gain may be supported before it is fixed:** Boon Reflection, Rhox Faithmender, Alhammarret's Archive and the like. None is today, nor in the compiler's next build.

## For Play (screen C)
`relay/engine-player-0.3.89/`, `PLAYER_API.md` §4zg. No new request. Show `AtLeast` as "at least" and each colour as "up to". A spell that leaves each player one creature isn't flagged; stop for it if the page wants to. No contract or checker folder: same shapes, only the version differs, so the compiler needn't re-pin for this.

## Magic scenarios to check
The report's three behave as written. Besides: at 1 life, Horizon Canopy counts for nothing, because paying its life would lose the game; at 2 life, one of two Canopies counts.

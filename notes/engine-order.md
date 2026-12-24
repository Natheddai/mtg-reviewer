# Engine order to the end of milestone 3 (user, 2026-12-24 23:07 UTC)

`REVIEWER_STATUS.md` "Next 3 slices" holds the order; this page says why. Deck cards are deck lines (Dain D, Frodo F, Slow Samurai S, Vrondiss V). The card list and what blocks each: `rulings/engine/ENGINE-2026-12-24-cast-while-resolving.md`, "Deck cards no plan covers yet".

**The user's order:** the three slices already set; planeswalkers as the general rule; the other cards marked "last", most deck cards per slice first; Banishing Slash, Underdark Rift and Mosswort Bridge approved, where they fit best.
**Limits:** one engine slice at a time; no supported card lost; no slowdown; no slice started that the remaining credit can't finish. A build and its review have lately cost $28 to $35 together. Before each start, compare that with what is left.

| # | Slice | Deck cards | Why here |
|---|---|---|---|
| 1 | Left-over 3: Depala (D), Konda's Banner (S), Banner of Kinship (S); Mystic Forge (F) if there is room | 3 | set before |
| 2 | Token copies: Helm of the Host (D, F), Cadric (D) | 3 | set before |
| 3 | Small separate shapes: Dáin Ironfoot, Glóin, Dwarven Vigilantes (D), Rhythm of the Wild, Taurean Mauler, Druid of Purification (V), Sensei Golden-Tail (S); Mystic Forge if left | 7 | set before. Slices have finished two to four cards each, so its ruling will probably split it |
| 4 | Planeswalkers, the rule | 0 (1 if there is room) | the user's second point; everything later that attacks or targets a planeswalker builds on it |
| 5 | The Wandering Emperor, The Eternal Wanderer, **Banishing Slash** (S) | 3 | the Slash needs the same two things as the planeswalkers, "up to one target" and "tapped creature" as a target, and makes nearly the Emperor's token |
| 6 | Barbarian Class, **Underdark Rift** (V), Summon: Yojimbo (S) | 3 | the most deck cards of what is left. Class levels and Saga chapters are one idea, abilities switched on by a number on the permanent. The Rift rolls a die, which Barbarian Class changes (706.6), and may target a planeswalker, so it comes after slice 4. Yojimbo's first chapter uses slice 5's target. First to drop: Yojimbo, to slice 7 |
| 7 | Crown of Gondor, Leonardo (S) | 2 | both turn on combat: the monarch changes hands by combat damage; sneak puts a creature in attacking the same player or planeswalker (702.190b), so it needs slice 4. Before 8, because with it every Slow Samurai card has its engine part, the first deck to get there |
| 8 | **Mosswort Bridge** (V), Lorehold Archivist (D) | 2 | both keep something in exile that one permanent's controller may cast from there. The Bridge is planned already (`notes/cast-while-resolving-walkthrough.md` §9). The Archivist's own spell makes a token copy, so it comes after slice 2 |

**Rulings:** 1, 2, 4 and 5 are written (`ENGINE-2026-12-24-left-over-cards.md`, `-token-copies.md`, `-planeswalkers.md`). 3: the reviewer of slice 1. 6: the reviewer of slice 4. 7 and 8, which touch casting and need a walkthrough: the reviewers of 5 and 6.

## In no slice
Five cards that no order covers, checked against the coverage line: with these, the slices above and the seven cards that wait for the compiler, all 38 missing deck lines are accounted for. **Not approved; suggested after slice 8:**
- Strionic Resonator (F) and Wyll's Reversal (V): one slice, copies and new targets on the stack.
- Mountain Stronghold and Cathedral of Serra (D): one slice, banding, a large change to combat for two lands.
- Chaos Dragon (V): with either; it needs the beginning of combat (slice 2), attacks on planeswalkers (4) and dice (6).

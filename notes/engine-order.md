# Engine order to the end of milestone 3 (user, 2026-12-24 23:07 UTC)

`REVIEWER_STATUS.md` "Next 3 slices" holds the order; this page says why. Deck cards are deck lines (Dain D, Frodo F, Slow Samurai S, Vrondiss V). The card list and what blocks each: `rulings/engine/ENGINE-2026-12-24-cast-while-resolving.md`, "Deck cards no plan covers yet".

**The user's order:** the three slices already set; planeswalkers as the general rule; the other cards marked "last", most deck cards per slice first; Banishing Slash, Underdark Rift and Mosswort Bridge approved, where they fit best.
**Limits:** one engine slice at a time; no supported card lost; no slowdown; no slice started that the remaining credit can't finish. A build and its review have lately cost $28 to $35 together. Before each start, compare that with what is left.

| # | Slice | Deck cards | Why here |
|---|---|---|---|
| 1 | Left-over 3: Depala (D), Konda's Banner (S), Banner of Kinship (S) | 3 | **merged** (engine PR 46, 0.3.69) |
| 2 | Token copies: Helm of the Host (D, F), Cadric (D) | 3 | **merged** (engine PR 47, 0.3.70) |
| 3a | Small shapes, combat: Dáin Ironfoot, Dwarven Vigilantes, Glóin (D) | 3 | **merged** (engine PR 48, 0.3.71), Glóin too |
| 3b | Small shapes, types and entering: Taurean Mauler, Rhythm of the Wild (V), Sensei Golden-Tail (S); Druid of Purification (V) not built | 3 | **merged** (engine PR 49, 0.3.72). The Druid was left out and moves to slice 5 |
| 4 | Planeswalkers, the rule | 0 | **merged** (engine PR 50, 0.3.73); the user's second point; everything later that attacks or targets a planeswalker builds on it |
| 5 | The Wandering Emperor, The Eternal Wanderer, **Banishing Slash** (S), Druid of Purification (V) | 4 | **merged** (engine PR 51, 0.3.74), all four; left out: myriad at a planeswalker, now in slice 8. The Slash needs the same two things as the planeswalkers, "up to one target" and "tapped creature" as a target, and makes nearly the Emperor's token. The Druid asks each player in turn and then destroys a group, as the Wanderer's last ability asks for each player and then sacrifices one; dropped, it goes to slice 8 |
| 6 | Barbarian Class, **Underdark Rift** (V), Summon: Yojimbo (S) | 3 | **next**; Class levels and Saga chapters are one idea, abilities switched on by a number on the permanent. The Rift rolls a die, which Barbarian Class changes (706.6), and may target a planeswalker, so it comes after slice 4. Yojimbo's first chapter uses slice 5's target. First to drop: Yojimbo, to slice 8 |
| 7 | **Mosswort Bridge** (V), **Mystic Forge** (F), Lorehold Archivist (D) | 3 | all three let a player cast a card from somewhere other than the hand because of one permanent. The Bridge and the Forge also show one hidden card to one player, in the same three places of the code (view, refusal text, preview) and with the same test, so together they cost little more than one. Both have a finished walkthrough. The Archivist's own spell makes a token copy, so it comes after slice 2; first to drop, it needs a new card layout |
| 8 | Crown of Gondor, Leonardo (S); myriad may attack a planeswalker (702.116a, no deck line); Yojimbo (S) if slice 6 left it | 2 or more | both turn on combat: the monarch changes hands by combat damage; sneak puts a creature in attacking the same player or planeswalker (702.190b), so it needs slice 4, and myriad's token asks the same choice |

**Changed 2026-12-24 by the review of slice 1:** Mystic Forge moved from the small shapes to the Bridge (it shares no code with the small shapes). That slice now has the most deck cards of the last two, so by the user's rule it comes before Crown of Gondor and Leonardo.

**Rulings:** written: token copies (`ENGINE-2026-12-24-token-copies.md`), 3a and 3b (`ENGINE-2026-12-24-small-shapes.md`), 4 and 5 (`ENGINE-2026-12-24-planeswalkers.md`), 6 (`ENGINE-2026-12-25-classes-dice-sagas.md`); the Bridge (`notes/cast-while-resolving-walkthrough.md` §9) and the Forge (`notes/play-from-exile-walkthrough.md` §7). To write: the Archivist, by the reviewer of 6, if 7 has room for it; 8, by the reviewer of 6 (it touches casting and needs a walkthrough).

## In no slice
Five cards that no order covers, checked against the coverage line: with these, the slices above and the seven cards that wait for the compiler, all 38 missing deck lines are accounted for. **Not approved; suggested after slice 8:**
- Strionic Resonator (F) and Wyll's Reversal (V): one slice, copies and new targets on the stack.
- Mountain Stronghold and Cathedral of Serra (D): one slice, banding, a large change to combat for two lands.
- Chaos Dragon (V): with either; it needs the beginning of combat (slice 2), attacks on planeswalkers (4) and dice (6).

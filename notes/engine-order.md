# Engine order to the end of milestone 3 (user, 2026-12-25 19:04 UTC)

`REVIEWER_STATUS.md` "Next 3 slices" holds the order; this page says why. Deck cards are deck lines (Dain D, Frodo F, Slow Samurai S, Vrondiss V). The card list and what blocks each: `rulings/engine/ENGINE-2026-12-24-cast-while-resolving.md`, "Deck cards no plan covers yet".

**The user's order:** the three slices already set; planeswalkers as the general rule; the other cards marked "last", most deck cards per slice first; Banishing Slash, Underdark Rift and Mosswort Bridge approved, where they fit best.
**Added 2026-12-25 19:04 UTC:** milestone 3 is complete at 303 of 305. After slice 8 come the slow big boards, then the five other cards, most deck cards per slice first. Mountain Stronghold and Cathedral of Serra are left as basic lands. Each ruling is written before the slice ahead of it merges.
**Added 2026-12-25 23:46 UTC:** while Duet is paused, this project (MtG Builder) builds and reviews the engine slices, beside the compiler and Play work. The "keep 20%" limit is lifted. The 0.8.0 test build comes first if they compete. Each slice is marked taken in `REVIEWER_STATUS.md` before it starts.
**Limits:** one engine slice at a time; no supported card lost; no slowdown; no slice started that a limit would cut off midway. A build and its review have lately cost $28 to $35 together.

| # | Slice | Deck cards | Why here |
|---|---|---|---|
| 1 | Left-over 3: Depala (D), Konda's Banner (S), Banner of Kinship (S) | 3 | **merged** (engine PR 46, 0.3.69) |
| 2 | Token copies: Helm of the Host (D, F), Cadric (D) | 3 | **merged** (engine PR 47, 0.3.70) |
| 3a | Small shapes, combat: Dáin Ironfoot, Dwarven Vigilantes, Glóin (D) | 3 | **merged** (engine PR 48, 0.3.71), Glóin too |
| 3b | Small shapes, types and entering: Taurean Mauler, Rhythm of the Wild (V), Sensei Golden-Tail (S); Druid of Purification (V) not built | 3 | **merged** (engine PR 49, 0.3.72). The Druid was left out and moves to slice 5 |
| 4 | Planeswalkers, the rule | 0 | **merged** (engine PR 50, 0.3.73); the user's second point; everything later that attacks or targets a planeswalker builds on it |
| 5 | The Wandering Emperor, The Eternal Wanderer, **Banishing Slash** (S), Druid of Purification (V) | 4 | **merged** (engine PR 51, 0.3.74), all four; left out: myriad at a planeswalker, now in slice 8. The Slash needs the same two things as the planeswalkers, "up to one target" and "tapped creature" as a target, and makes nearly the Emperor's token. The Druid asks each player in turn and then destroys a group, as the Wanderer's last ability asks for each player and then sacrifices one; dropped, it goes to slice 8 |
| 6 | Barbarian Class, **Underdark Rift** (V); Summon: Yojimbo (S) not built | 2 | **merged** (engine PR 52, 0.3.75). Yojimbo was left out whole for size, as planned; now slice 11 |
| 7 | **Mystic Forge** (F), **Mosswort Bridge** (V) | 2 | **merged** (engine PR 53, 0.3.76), both. Both show one hidden card to one player and let that player play it from there, in the same places of the code and with the same test. Lorehold Archivist left this slice: it needs a card layout of its own |
| 8 | **Crown of Gondor**, **Leonardo** (S) | 2 | **merged** (engine PR 54, 0.3.77), both; myriad at a planeswalker (702.116a, no deck line) left out, O-81; both turn on combat: the monarch changes hands by combat damage; sneak puts a creature in attacking the same player or planeswalker (702.190b), so it needs slice 4, and myriad's token asks the same choice. First to drop: myriad, then Leonardo whole. Step 0: what a leaving player still controls is exiled (review of slice 7) |
| 9 | The slow big boards (O-69), Mask of Memory (O-52) | 0 | **merged** (engine PR 55, 0.3.78), both. Play seed 9757 never ended; it now ends in about three minutes |
| 10 | Strionic Resonator (F), Wyll's Reversal (V): copies and new targets on the stack. Chaos Dragon (V) not built | 2 | **merged** (engine PR 56, 0.3.79), both. The most deck cards of what is left. Chaos Dragon was left out for size, as planned; now slice 10b |
| 10b | Chaos Dragon (V); the wording of 35 cards that still read wrong (the user's card check, point 7) | 1 | **merged** (engine PR 57, 0.3.80), both; 40 texts changed. Before Yojimbo, in the user's order of 2026-12-25 23:46 UTC. The wording must be right before the soft release, and is small enough to ride along |
| 11 | Summon: Yojimbo (S), with the rule for Sagas | 1 | **merged** (engine PR 58, 0.3.81). Alone, because Sagas are a full build session (237 legal cards use them). Rules and design: row 4 of `ENGINE-2026-12-25-classes-dice-sagas.md` |
| 12 | Lorehold Archivist (D) | 1 | **merged** (engine PR 59, 0.3.82). A new card layout (prepared creatures), `ENGINE-2026-12-26-prepared.md` |
| 13 | Klauth's Will froze the game on a board with many mana sources | 0 | **merged** (engine PR 60, 0.3.83). A fault found by the Play 0.9.0 builder; no ruling file |

**Changed 2026-12-24 by the review of slice 1:** Mystic Forge moved from the small shapes to the Bridge (it shares no code with the small shapes). That slice now has the most deck cards of the last two, so by the user's rule it comes before Crown of Gondor and Leonardo.

**Rulings:** written: token copies (`ENGINE-2026-12-24-token-copies.md`), 3a and 3b (`ENGINE-2026-12-24-small-shapes.md`), 4 and 5 (`ENGINE-2026-12-24-planeswalkers.md`), 6 and 11 (`ENGINE-2026-12-25-classes-dice-sagas.md`), 7 (`ENGINE-2026-12-25-hidden-cards.md`, which replaces the two old walkthrough sections), 8 (`ENGINE-2026-12-25-monarch-sneak.md`, its own walkthrough), 9 (`ENGINE-2026-12-25-slow-boards.md`), 10 (`ENGINE-2026-12-26-stack-copies.md`, its own walkthrough), 10b (`ENGINE-2026-12-26-chaos-dragon-wording.md`, its own walkthrough). 12 (`ENGINE-2026-12-26-prepared.md`, its own walkthrough). None left to write.

## In no slice
Mountain Stronghold and Cathedral of Serra (D): banding (702.22), moved to the long tail by the user 2026-12-25. They play as basic lands.

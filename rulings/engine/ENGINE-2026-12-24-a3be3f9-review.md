# Review: engine PR 43, casting while resolving, and the Norn's Annex crash (head `a3be3f9`)

**Verdict: approved and merged** (`e047260`). Date: 2026-12-24. Reviewer: Opus, one fresh session (Duet), which did not build it. Ruling: `ENGINE-2026-12-24-cast-while-resolving.md`, walkthrough `notes/cast-while-resolving-walkthrough.md`; two points added by the user (12-24): the crash (`notes/engine-asks-annex.md`, Play O-28) and five slow games. Engine 0.3.66, DSL **v0.44** (new, open), D100, O-42 closed, O-68 and O-69 new, PlayerApi 1.22.0.
CI at the head, all green: 1,717 tests (1,707 in `suite`, 18 minutes; 10 in `surface`), 1,000 random games in four jobs with every floor met (160 free casts made, 52 declined, 25 taken back, 10 with an additional cost), `dist-check`, `lint` (https://github.com/Natheddai/mtg-engine/actions/runs/51648316943).

**In plain terms:** you can now cast a spell for free in the middle of another card's effect. Rishkar's Expertise (Vrondiss) and Buster Sword (Frodo, Slow Samurai) are new; they count in the deck lines after a compiler slice on DSL v0.44. A red creature that has died is still a red source, so Torbran adds 2 and protection from red holds. Attacking into Norn's Annex with 40 creatures no longer runs out of memory.
**Not built:** row 3, Mosswort Bridge (Vrondiss), as the ruling expected. It stays on that ruling and walkthrough §9.

## Checked
- The whole `src/MtgEngine` diff against the ruling, the walkthrough and the CR; all new tests; D100 and `PLAYER_API.md` §4q. Both card files against the stored card texts, and every Wizards ruling on the two cards (3 and 10).
- **How the first card goes on after the free cast** (the builder's first question): right. The rest of the list travels with the cast's own payment and stack steps and runs once on every path: cast, declined, taken back, kept off the stack by a replacement, a cost that waits for a choice, the caster leaving. Nobody gets priority in between; the triggers wait (608.2g, 117.3b, 603.3).
- **Free equals paid.** Every supported card that can be cast (4,288), once with mana and once by a free cast while an ability resolves: the same events for every one, from the cast to the end of its resolution. Six were offered in neither game, rightly (nothing to counter or enchant).
- **Older cards.** All 4,290 cards that compiler `7a002ab` counts as supported keep verdict and note in `check-card`, 0.3.65 against 0.3.66. DSL v0.43 is byte for byte the relayed one, and v0.44 only adds.
- **Ablations:** the ten in the tests, and one made in the code (an Adventure judged by the whole card's mana value): its test fails, and no other.

## The crash
- **Fixed, and quick.** 40 attackers with 32 creatures for mana: offered in 57 ms and paid in 11 ms; 100 attackers: 204 ms and 17 ms. Two Annexes, or too little mana and life: refused in under 20 ms.
- **The same payments on small boards.** Every choice of sources and of halves on boards of 1 to 4 attackers, old listing against new: 136 answers, the same ones accepted, the same life and mana after each. The builder's test does the same for 1,500 random costs.
- **Listed once per count, in the old order,** so the payment used when a player names none is unchanged. Only a list of ways to pay for an *ability* with more than six such symbols is shorter; no card has one.
- **The games themselves,** played here with 0.3.66 in Play's own runner (PR 20's build, memory capped at 4 GB): seeds 7389 and 7349, which ran out of memory after about 5 minutes on 0.3.60 (Play, and the builder again), ran 15 minutes at under 300 MB and were then stopped, unfinished. So the crash is gone, but nobody has seen either game end yet; Play's full finish line will show it.

## The five slow games
**Recorded, not fixed, and that is right:** the cause is general and needs its own slice (engine O-69; the table by seed is in the engine's `reports/2026-12-24-90e11ee.md`).
- 7333, 7433 and 7439 are long games whose boards grow to 60 to 90 permanents; 7479 and 7491 lose most of their time in the bot's previews of combats in which tokens multiply (150 to 250 permanents). Every creature's characteristics are worked out anew at each read (I10).
- **What I checked:** 7333 stopped at turn 80, and 7439, 7479 and 7491 at turn 48, all end normally, replay from the log and match. So nothing hangs or loops up to there. I didn't repeat the builder's time counters.
- **7433 has two stories.** Play's report (PR 20) says it also ran out of memory at a 4 GB cap, in the bot's block preview; the engine's report counts it as slow only. Here it did neither within the time given: 10 minutes on 0.3.60 and 15 on 0.3.66, both at that cap, both near 250 MB. Previews price attacks through the same corrected code, so if that was Annex, it is fixed. Play's rerun settles it.

## Findings, none blocking
| # | Finding | Supported card? | Goes to |
|---|---|---|---|
| 1 | **The suggested payment for an attack wastes life, down to 0.** 3 attackers, 6 life, two creatures that can make {W}: it suggests no mana at all, and the player pays 6 life and loses. One symbol paid with life was enough. Old, since 0.3.42. The builder saw it with 40 attackers; it happens on small boards too. A spell with such symbols has the same rule | **Yes: Norn's Annex (Frodo).** Play's bots take the suggestion as it is | step 0 of `ENGINE-2026-12-24-left-over-cards.md`; a failing test is ready |
| 2 | Seed 7433 is called slow in one report and out of memory in another; not reproduced here, see above | no card | Play's finish line on 0.3.66 |

The failing test and the measuring tools are in `notes/cast-while-resolving-review-probes.cs.txt`.

## The report's Magic scenarios
All three are right.
1. Rishkar's Expertise with a 4/4: draw four, then cast one card of mana value 5 or less, also one just drawn (rulings 2017-02-09).
2. Buster Sword on a 1-power double striker: 4 damage twice, each time a draw and a spell of mana value 4 or less.
3. "Spells cost {2} more": the free spell still costs {2}, and isn't offered if you can't pay (118.9d).

## Generality
`castFree` takes any spell filter by type, subtype and colour, a printed or counted limit, "or less" or "equal to", in spells, triggers and activated abilities; by the ruling's count that is what about 35 legal cards say. Cascade, discover and hideaway need another place to cast from, which is refused by name, as are more than one spell, a copy and an opponent casting.

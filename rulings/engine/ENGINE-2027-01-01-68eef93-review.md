# Engine review: effects on a described group, proliferate and scry everywhere (0.3.97, PR 78)

Verdict: approve, after one repair. Head `68eef93` (code `6c51bd6`), merged as `a67b6dc`. First head `395b3b2`: the cards were right, three small things were mended by a fresh builder. Ruling: `ENGINE-2027-01-01-groups-proliferate-modes.md`, all but its last part (modes). New: D133, Card DSL v0.52 (`v06.describedGroups`). No new request.

**In plain terms:** "Destroy all white creatures", "attacking creatures get +1/+0" and "proliferate" work wherever a card says them. 239 more cards can come in with the compiler's next step. "Creatures can't block this turn" now also holds for a creature that arrives later. Nothing is needed from you.

## Found, and mended before the merge
1. `card-dsl.v0.52.json` still asked for files stamped 0.51, so GitHub's `suite` and `surface` failed at schema conformance.
2. **Wrong counters, since 0.3.96 (122.1):** in a list, "put a hone counter on each Equipment you control" put a +1/+1 counter. Alone it was right. None of the 7,405 cards the compiler reads has such a list. It keeps its kind now; the new test covers hone, charge and +1/+1, alone and in a list.
3. `docs/CODE_MAP.md` was stale.

## Checked
- CI green on the merged head: suite, surface, the 1,000 games in four shards, dist-check, lint. `dist/`: every SHA256 matches. Time of the suite: 25 minutes for 0.3.96, 25 and 20 for the two heads of this one; the games take the same.
- **611.2c** (builder's question 1; `notes/probes-groups/Probe78.cs.txt`, probe L), by real declarations: a creature that arrives later, mine taken by the opponent (can't block for them), theirs taken by me with haste (can attack), a flier that lost flying (can't block) and a walker that won it (can), with 27 effects on the board, and one that lost all abilities. Spells, triggers and activated abilities, in files of every version, take the live rule. Over at cleanup; one chosen creature keeps today's shape.
- **Who is in the group** (probe C): 158 different group effects on 471 random boards, against the description read on the printed looks by other code than the engine's: 1,601 touched, 1,118 spared, no difference.
- **One sentence, one set** (question 2): 21 cards have such a pair; each read, each is one sentence.
- **Too much let in?** (question 3, probe B.) Every different effect of every card, 1,949, beside "you gain 7 life": 1,149 new lists are taken, and for each the loader takes the effect alone too. 1,111 played beside the effect alone; one difference, the counters above. (Dragon Tempest shows in the print: its trigger doesn't fire on that board.)
- **At once, indestructible, other, proliferate:** the builder's tests read; they show three "dies" triggers each, an indestructible one left, and proliferate asking its controller for any number of permanents and players. Regeneration isn't in the engine.
- **No card throws the loader** (7,405 cards, three versions); Alley Evasion is refused with a reason.
- **Random games** with decks of the real new cards: 371 games, 330,000 answers, no fault.
- **Cards read against print:** 60 by `random.Random(20270101).sample`, and about 40 more with unusual words: all right.
- **No card lost:** the compiler's supported cards (6,400 then, 6,911 faces and tokens) load to byte-identical definitions in 0.3.96 and 0.3.97. **No slowdown:** the games' jobs on GitHub took 10.5 minutes in all, 10.9 before; the builder's processor times agree.

## The next slice
`ENGINE-2027-01-01-modes-players.md`: each mode of a "choose one" spell (76 cards with small ones), then effects on a chosen player (98). All 421 waiting cards are sorted in `notes/group-3-after-groups-cards-2027-01-01.tsv`. The compiler's `COMPILER-2027-01-01-described-groups.md` can start: its folders are in `relay/`.

## Cost
Build $14.92, repair $4.02, this review about $9 (their own counters, this one read just before the record).

## Magic scenarios to check
The report's three behave as written.

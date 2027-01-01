# More cards: the ten flagged cards, the ranking, and whether 5,000 is reachable (2026-12-31)

Compiler `a150d6c` (4527 of 32502 supported), engine manifest 0.3.86 (same shapes as 0.3.82). Made with `tools/bucket_rank.py`; run it again after each slice and rank from the new `card-status.tsv`.

## The ten cards flagged by a script: all ten are right
Read against the printed text, Wizards' rulings (`tools/card_rulings.py`) and the compiled data, then played on the pinned engine. No fault in the compiler, the engine or the text check, so no other card to look for.

| Card | How it was played |
|---|---|
| Chaos Dragon, Druid of Purification, Summon: Yojimbo, Wyll's Reversal | their scripts in the compiler's `tools/card-play/scripts.json`, run again: all pass |
| Bloodcrazed Neonate, Deflecting Swat, Founding of Omashu, History of Benalia, Hulk, Brutal Brawler, Ruric Thar, the Unbowed | new scripts, `notes/more-cards-scripts-2026-12-31.json`: all pass |

One limit, already known and not these cards' fault: engine O-84 (R-13), a forced attacker and The Eternal Wanderer.

## The finding
27,747 of the 27,975 unsupported cards fail in the compiler, sentence by sentence. Most simple ones use only parts we already support elsewhere ("{2}, {T}:" and "you gain 3 life" both work, together they don't). So the largest groups are not keywords but **combinations**: first in the compiler, then in the engine, which allows each effect only in listed places and with listed targets.

## Order (cards each group finishes; upper bounds, see the tool's notes)
| # | Group | Finishes | Needs |
|---:|---|---:|---|
| 1 | Known triggers, costs and effects joined freely | about 510 | compiler only: `COMPILER-2026-12-31-combine-known-parts.md` |
| 2 | Auras (140), cycling and landcycling (118), "your Slivers have ..." (59), prowess (36), exalted (24), simple modal spells (9) | about 380 | compiler only: `COMPILER-2026-12-31-auras-cycling-groups.md` |
| 3 | Any described target ("nonblack creature", "creature with flying", "nonland permanent") and every common effect in every place (untap, tap, bounce, discard, proliferate in spells, triggers and abilities) | about 980 | engine, then a compiler slice |
| 4 | Two or three effects in one ability; tokens with two types, tapped, or attached to; modal triggered abilities (held follow-up) | about 370 more | engine, then compiler |
| 5 | Discard by other players | up to 350 | engine, then compiler |
| 6 | Mill, and with it surveil | up to 240 + 135 | engine, then compiler |
| 7 | -1/-1 counters, infect, wither, toxic | up to 205 | engine, Opus |
| 8 | Regenerate 180, kicker 160, morph and megamorph 115, crew 60, flashback on more spells 50 | as listed | engine; each its own slice |

**Counts after group 1** (compiler PR 40, `tools/bucket_rank.py` again; the order stays):

| # | Read by the compiler already, waiting on the engine alone | Needs both, upper bound |
|---:|---|---:|
| 3 | 549: a described target or group 370, one plain effect in a new place 168, "player or planeswalker" 11 | 354 |
| 4 | 320: two or three effects in one ability | 152 |
| 5 | | 350 |
| 6 | | 246 + 136 |

So each engine slice pays at the next re-pin, before any compiler work. Examples and shapes: the compiler's `reports/2026-12-31-c9517b6.md`.

**Repair ruled into the loop slice (`ENGINE-2026-12-31-repeat-a-loop.md`), one argument, 23 cards:** an activated ability that targets by power, toughness or mana value is never offered (`QualityMatches` in `Engine.cs` needs `full: true`; cause and proof: `rulings/compiler/COMPILER-2026-12-31-3a82d78-review.md`). With it, the checker should use a creature's and a land's own activated abilities, as it does for artifacts: that gap hid the fault.

**Group 3, split (2027-01-01, engine 0.3.90, cards the compiler reads already, upper bounds):** one effect on one described permanent or on itself 347, ruled in `ENGINE-2027-01-01-one-effect-any-permanent.md`; then groups, players, graveyard cards and the rest about 320. Cards with two or three effects in one ability (group 4): 366.

- **Held follow-ups.** Modal triggered abilities finish 15 cards alone and 33 after group 3, because most of their modes need group 3 first: take them inside group 4. X on a permanent used by its own entry is on about 100 cards but finishes about 15: after group 4, unless a card asks for it.
- **Multi-face cards** (split 123, modal double-faced 98, flip 19): only about 26 have two faces we can read today. Later, when the faces are.
- After group 1, each engine widening finishes cards with little new compiler work, because the joining is already general.

How far to trust it: groups 1 and 2 were tested, not only counted. Joined by the crude reader, 421 of 429 different abilities in group 1 and 171 of 178 in group 2 passed the engine's own checker (0.3.86). Read by hand: 22 random cards from group 1, 1 wrong ("Boast" adds a rule the crude reader dropped); 12 such cards are marked `trap` in `notes/more-cards-candidates-2026-12-31.tsv`. Groups 3 to 8 are counts only.

## Is 5,000 reachable by Jan 6, 9 PM Mountain?
**Yes, with the compiler alone:** 473 more cards are needed. Groups 1 and 2 hold about 880; allowing for cards the text check or a script turns away, expect 5,200 to 5,350 after both. The engine lane adds to that only if group 3 is merged in time. Cost at $26 to $35 a slice: groundwork, two card slices and the check of 100 cards about $120; the rest is for the engine queue and group 3.

## Engine lane, after the current queue
1. `any-target, any-place` (group 3): Opus, DSL schema. Opens with the engine's part of the schema review (`notes/schema-review-2026-12-31.md`).
2. `effect lists, tokens, modal triggers` (group 4): Opus; walkthrough, as triggers with modes are chosen when put on the stack (603.3c).
3. Mill and surveil with discard by others (groups 5, 6).
4. X on a permanent used by its own entry (107.3m).

The reviewer of the slice before writes each ruling, after a fresh run of the tool.

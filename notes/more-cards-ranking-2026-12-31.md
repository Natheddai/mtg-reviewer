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
| 1 | Known triggers, costs and effects joined freely | done: 484 | `COMPILER-2026-12-31-combine-known-parts.md` |
| 2 | Auras (140), cycling and landcycling (118), "your Slivers have ..." (59), prowess (36), exalted (24), simple modal spells (9) | done: 473 | `COMPILER-2026-12-31-auras-cycling-groups.md` |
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

**Counts after group 2** (compiler PR 41, engine 0.3.90, `tools/bucket_rank.py`, which now also reads the costs and triggers the engine has):
- **Compiler only, next:** 158 cards by costs and triggers, 27 by keyword lines with protection: `COMPILER-2027-01-01-costs-and-triggers.md`.
- **Waiting on the engine alone after that:** 696 (542 today, 154 more once those costs and triggers are read). Groups 3 and 4 hold nearly all of them.
- **Needs both, upper bounds:** discard by others 377, mill 266, infect and -1/-1 counters 221. The order of groups 5 to 8 stays.

**For the engine lane, small and found in these two slices:**
1. **Done in 0.3.92.** Repair, one line, Infernal Scarring and every later card like it: a single permanent that leaves is asked for its own "dies" abilities after it left, so one that an Aura gave is lost (603.10a). Cause and tried repair: `rulings/compiler/COMPILER-2027-01-01-e03ab32-review.md`.
2. **"Sacrifice another creature" as a cost:** the cost's selector takes no `other`. 178 cards have it, 14 of them wait on nothing else.
3. **"Exile this card from your graveyard" as a cost:** 84 cards, most with an effect from groups 3 and 4.
4. **A colour in "whenever a player casts a red spell"** (31 cards).
5. The checker: 16 cards stop because it looks for a hand or graveyard ability of a noncreature permanent after casting it (the compiler's `reports/2027-01-01-7231faa.md`).

**Counts after costs and triggers** (compiler PR 42, tried on engine 0.3.91): 461 cards come in with the next compiler slice (`COMPILER-2027-01-01-engine-0.3.91.md`). Up to 883 more are read by the compiler and wait on the engine alone. New or changed asks, all refused by the 0.3.91 checker:
- "Sacrifice another ..." 173 cards, 59 wait on nothing else; "Exile this card from your graveyard" 82 / 22; "Discard a creature card" and the like 38 / 22. For the first and third the manifest's position lists already name `other` and `types`; only the cost's `objectScope` says the source alone.
- A colour in "whenever a player casts a red spell" 16; sacrifice for mana 8 (Ashnod's Altar, Phyrexian Altar).

**Counts after the move to engine 0.3.91** (compiler PR 43, 6211 cards, `tools/bucket_rank.py` on 0.3.92):
- **Compiler only, next:** 188, tried on the checker: `COMPILER-2027-01-01-return-exile-clue.md`. The tool showed 128 of them, 20 wrong (Exhaust, Boast, Power-up, two colours read as both).
- **Waiting on the engine alone:** 892, by the builder's rough count: a described target among two or more effects 222, other lists of effects 168, one effect of another shape 388, modes 85, a sacrifice cost 27. So group 4 (two or three effects in one ability) now opens the most, about 390, then the rest of group 3.
- **Needs both, upper bounds:** discard by others 378, mill 266 and surveil 127, infect and -1/-1 counters 223, regenerate 216, kicker 159, morph 120, crew 71.
- **Small asks, new:** a colour inside a member of a described target ("target white or black creature", "black or red permanent") about 15 cards; three or more `addMana` in one ability (Crystal Quarry, the Attendants) about 10; living weapon 11, its expansion is in the manifest but refused; the checker stops at an Aura that returns itself to hand, 12.

**Groups 3 and 4 counted card by card** (2027-01-01, the 892 cards of compiler PR 43 that wait on the engine alone, each judged by the 0.3.95 manifest; `notes/probes-stack-preview/effects-alone.py.txt`):
- **Two or three effects: 395.** 247 of them join effects that each work alone already; with draw then discard (34), modes (53) and the supertype Snow (15) that is the next slice, `rulings/engine/ENGINE-2027-01-01-effect-lists.md`, 349 cards (`notes/effect-list-cards-2027-01-01.tsv`).
- **One effect of another shape: 382.** A group ("each attacking creature", "destroy all white creatures") 138, a card in a graveyard 51, discard 44, a player (life, draw, damage) 41, mana 17, proliferate 16, scry 11, the rest smaller or mixed.
- After both, lists that also need one of these shapes: about 110 more, and 32 modal spells.

**Counts after return, exile, Clue and Food** (compiler PR 44, 6400 cards, `tools/bucket_rank.py` on 0.3.95):
- **Compiler only: 23 cards** (`notes/known-parts-left-2027-01-01.tsv`), too few for a slice of their own, so they go with the next re-pin. The tool showed 64. By hand: 15 have a keyword before the ability (Boast, Exhaust, Power-up), 10 two colours read as both, 16 were read wrong by the tool or refused once read right.
- **Waiting on the engine alone:** the 349 of the effect lists, then the rest of group 3 (about 380).
- **Small asks, new, each tried on the 0.3.94 checker:** an Aura's or Equipment's trigger that destroys its host ("When enchanted creature is dealt damage, destroy it") 5; "enters tapped unless you control a planeswalker" 10 lands (the `unless` takes no such type); `stats` inside a member of `anyOf` (Exorcise, Make Your Move); `anySubtypes` in a static's `affected` (Timber Protector); `not` in `activateIf` (Security Detail); damage to the trigger's object (Powerstone Minefield); `anyOf` in a trigger's source (Canoptek Spyder).

**After engine 0.3.96** (583 cards of compiler PR 43 still wait on the engine, each tried on its loader; `notes/group-3-rest-cards-2027-01-01.tsv`): groups 177, with proliferate and scry 230; then modes 56; a chosen or each player 132; graveyard cards 68; colour in a cast trigger, mana in lists, counterspell abilities 35; the rest 62.

**After engine 0.3.97** (421 cards the compiler at `1a6a057` reads still wait on the engine, each tried on its loader; `notes/group-3-after-groups-cards-2027-01-01.tsv`): "choose one" and small ones 76; a chosen player or you 98; a graveyard card 70; each player 36; colour in a cast trigger, mana, counterspell abilities 36; the rest 105.

**After engine 0.3.98** (343 of those 421 left; `notes/group-3-after-modes-cards-2027-01-01.tsv`): a chosen player or you 96; a graveyard card 70; each player 36; colour in a cast trigger, mana, counterspell abilities 36; the rest 105. Beside them the 46 of `notes/engine-ask-small-shapes.md`.

**Counts after the effect lists** (compiler PR 45, 6754 cards, `tools/bucket_rank.py` on 0.3.96):
- **Compiler only: no group of 100.** The tool shows 56, most of them the false hits named above. "Look at the top N cards ... reveal a card ... the rest on the bottom in a random order": 18 tried with a known description, about 12 more in a spell or behind a cost.
- **Waiting on the engine alone: 667**, 229 of them in engine PR 78 (groups, proliferate, scry), then modes 56, players 132, graveyard cards 68, small ones 35.
- **Needs both, upper bounds:** discard by others 380, mill 268 and surveil 138, infect and -1/-1 counters 225, regenerate 219, kicker 159, morph 121, crew 76. "Look at the top cards, then put them back in any order" 14, "one into your hand, the rest into your graveyard" 16.

**Repair ruled into the loop slice (`ENGINE-2026-12-31-repeat-a-loop.md`), one argument, 23 cards:** an activated ability that targets by power, toughness or mana value is never offered (`QualityMatches` in `Engine.cs` needs `full: true`; cause and proof: `rulings/compiler/COMPILER-2026-12-31-3a82d78-review.md`). With it, the checker should use a creature's and a land's own activated abilities, as it does for artifacts: that gap hid the fault.

**Group 3, first part merged (0.3.91, engine PR 72):** 346 of the 347 load; 343 are read right, and Broken Wings, Return to the Earth and Make Your Move need the compiler's mend in `rulings/engine/ENGINE-2027-01-01-8293f6c-review.md`. With the next part: `stats` inside a member of a described target, the supertype Snow, "up to one".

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

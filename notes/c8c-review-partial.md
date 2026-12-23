# C8c review, partial (compiler PR 21, head 2b98b9a). Stopped at the context cap; no verdict yet, not merged.

## Checked, no problem found
1. All nine deck cards recompiled and read against Oracle text (Patchwork Banner, Chronicle of Victory,
   Vanquisher's Banner, Door of Destinies, Dragon's Hoard, Thran Power Suit, Stoneforge Masterwork, Shadowspear,
   Storm-Kiln Artist). CR 702.11/702.12 (Shadowspear), 702.21 (ward), 707.10 (copy), 205.3 (subtypes).
2. Floor 143 -> 133: verified. The 2000 cards of c54beac's golden corpus, judged by the new oracle with
   schema/card-dsl.v0.36.json: 143 supported before and after, 0 flips in support or cause.
5. card-status.tsv fully-supported names, c54beac -> head: see counts below; section 3 is left out (ruling allows).

## Left to do
3. mtg_compiler/oracle_v06.py against schema/oracle/ManifestOracle.cs.txt, and every changed test expectation.
4. The five checker-rejected cards (Boneclub Berserker, Borderland Behemoth, Earth Servant, Guidelight Synergist,
   Tempest Djinn) and the 20-card sample in reports/2026-12-23-c8c.md.
5. Deck figures 52/59/46/51 and corpus 4112 from deck-report.md / corpus-line.md.
- CI on head: lint green; test (3.10), test (3.13), corpus-line were still running.
- Then: merge if approved and green, review file, relay, STATUS, slice-costs line.
- For C8d: park C8c section 3.
- Counts: fully supported 4068 -> 4112, lost 0, new 44.

## Part 2
3. DONE. oracle_v06.py ports every hunk of the ManifestOracle.cs diff one for one (chosen positionsSince/triggerSourceOf,
   named counters in enums and addCounters, removeKeywordGroup). Only test expectations changed beyond version numbers:
   3 new amount kinds (test_amounts), Shadowspear no longer expected unsupported (test_deck_report), checker pin
   0.3.54/6a955d2 (test_engine_checkcard), floor 143 -> 133 (verified in part 1). No problem found.
4. DONE. Five rejected cards: compiled JSON matches Oracle text (Boneclub, Behemoth, Earth Servant, Guidelight,
   Tempest Djinn). Checker fault, not compiler: CheckCard.AssertSelfStaticsLive sums the entry's fixed Power/Toughness
   (0 for a counted amount), so any self boost whose count is above 0 on the probe board is refused. Carry to engine.
   They are not counted supported.
   Sample: 20/20 match Oracle text (part 1's cards plus the 15 others recompiled). CR 707.10, 301.5, 303.4, 611.2c, 605.1a.
5. DONE. Decks 52/79, 59/76, 46/73, 51/77; corpus 4112/32502 (deck-report.json, corpus-line.md).
Verdict pending CI on 2b98b9a.

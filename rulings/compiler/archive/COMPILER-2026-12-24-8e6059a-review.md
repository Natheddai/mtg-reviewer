# Review: compiler PR 24, C9a re-pin to engine 0.3.58 (head `8e6059a`)
Reviewer: Sonnet. Verdict: **approved**. CI on the head: test 3.10/3.13, corpus-line, lint all success. Merged `ab7955b`.

Numbers: decks **Dain 61→66/79, Frodo 62→64/76, Samurai 51→57/73, Vrondiss 53/77** (pass bar met). Corpus **4244→4276**/32502, precon 154/652, own 205→218/280.

## Checked
- Ruling sections 1 to 6 against the diff. Vendored checker folder and schema files equal the relay.
- `test_batch13.py`, `test_text_check.py`, `test_real_card_copies.py`, `test_engine_checkcard.py`: 63/63 with the engine checker.
- All 39 gained cards read against Oracle text; the 13 deck cards' JSON read against it too (Metalcraft 207.2c is only a label, myriad 702.116a, once each turn per the printed limit, alternative cost 118.9): none wrong.
- Lost 7: Agony Warp, Bounty of Might, Martial Glory, Seeds of Strength (601.2c), Mycoid Shepherd, Vivien's Jaguar (both rightly refused), Shattered Angel (below).
- Wrong cards: Jaguar now leaves its ability as residue; the three "permanent card" cards list artifact, creature, enchantment, land (110.4a); no supported instant or sorcery says "target" twice.
- Text check runs in `corpus-line`, imports nothing from the compiler; dropping or changing any meaningful field of the new deck cards makes it flag. Reviewed list: the ruled five and Loran (O-31), all sound.
- `CLAUDE.md` move: no rule lost (commands and work rules are in `docs/WORKING.md`); plugin fallback lines gone.

## Engine finding (for an engine slice): Shattered Angel
A fault in the **checker**, not shown to be in play. `CheckCard.DriveEntries` (new in E9a, `CheckCard.cs:926`) drops the source's `Controller` before matching its blank card, then puts the blank in under player 0 only. "Whenever a land an opponent controls enters" can never fire there, so it reports "placed 0 times" (603.2). Same JSON with `controller: you` passes; 0.3.56 passed because it did not drive the trigger. Fix: put the blank under player 1 when the source says `opponent`, and test that case. The card counts again at the next re-pin.

## Findings, none blocking
1. `docs/WORKING.md` "Docs lint" says "this file" and "above" where it means `CLAUDE.md`. Next compiler slice.
2. The shared-target refusal covers spells only; no supported ability needs it today.

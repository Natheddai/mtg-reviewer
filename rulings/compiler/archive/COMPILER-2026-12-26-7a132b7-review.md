# Review: compiler PR 34, C18, Summon: Yojimbo and Lorehold Archivist (head `7a132b7`, merge `af253b9`)
Reviewer: Sonnet. Verdict: **approved**. CI on the head: test 3.10/3.13, corpus-line, lint all success.

**Milestone 3 cards are done: 303 of 305.** Decks **Dain 76→77/79, Frodo 76/76, Samurai 72→73/73, Vrondiss 77/77**. The two left are Mountain Stronghold and Cathedral of Serra (basic lands, user). Corpus **4522→4527**/32502, precon 175/652, own 276→278/280. No card lost.

## Checked
- Vendored checker DLLs and `schema/` against relay `0.3.82/`: identical.
- Both cards' compiled JSON against the engine's shape files (`saga-summon-yojimbo.json`, `prepare-lorehold-archivist.json`): same abilities.
- The three other gained cards (History of Benalia, Founding of Omashu, Abigale): compiled JSON against oracle text. Not played, as the report says.
- `tools/play_cards.py` for Yojimbo and Archivist: 5 scripts pass; with `--mutants` all 8 removals fail.
- One ablation: the "Sacrifice after" check removed, `tests/test_sagas.py` fails.

## Findings (none block; fix when the file is next touched)
1. `HANDOFF.md` still gives the old corpus and deck lines (4522; Dain 76/79, Samurai 72/73).
2. A chapter reading only "It gains flying until end of turn" compiles with `ref: triggerObject`, which in a chapter has nothing to name. No supported card has it. Refuse that ref in a chapter.
3. A Saga with no reminder text skips the "Sacrifice after" check.

No Magic reading without an official ruling.

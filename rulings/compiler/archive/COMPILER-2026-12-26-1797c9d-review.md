# Review: compiler PR 30, C14b, the last eight waiting cards (head `1797c9d`, merge `689a393`)
Reviewer: Sonnet. Verdict: **approved**. CI on the head: test 3.10/3.13, corpus-line, lint all success.

Numbers: decks **Dain 76/79, Frodo 74→75/76, Samurai 67→70/73, Vrondiss 71→75/77** (296/305, as the ruling expected). Corpus **4478→4488**/32502, precon 169→174, own 263→271/280. No supported card lost.

## Checked
- The eight compiled cards, and Elven Chorus and Sphinx of Jwar Isle (the two others gained), read against their text: all match.
- Deck files: additions only. Card status: exactly 10 cards became supported.
- Card scripts read: each risk in the ruling has a check, and C14a's finding (Helm "on your turn") now has a script. CI runs them with the removal checks.
- Ablation: with the level-order check in `class_levels.py` removed, its test failed.
- Scripts were not run locally.

## Findings
1. One older test still looked up a phrase this slice removed, so CI failed on `1060cc8`. The builder fixed it in `1797c9d` before merge.
2. Mask of Memory: compiler `main` already writes the form engine 0.3.78 asks for.

No Magic reading without an official ruling.

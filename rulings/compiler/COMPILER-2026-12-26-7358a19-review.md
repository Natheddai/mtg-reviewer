# Review: compiler PR 31, C15, Crown of Gondor and Leonardo (head `7358a19`, merge `2f82561`)
Reviewer: Sonnet. Verdict: **approved**, after one fix. CI on the head: test 3.10/3.13, corpus-line, lint all success.

Numbers: decks **Dain 76/79, Frodo 75/76, Samurai 70→72/73, Vrondiss 75/77** (298/305, as the ruling expected). Corpus **4488→4498**/32502, precon 174/652, own 271→273/280. No supported card lost.

## Checked
- The eight non-deck cards gained, and Leonardo, Crown of Gondor and Mask of Memory, read against their text: all match.
- Vendored engine files are byte-identical to `relay/` (0.3.78). Card status: exactly 10 cards became supported.
- Card scripts read: each risk in the ruling has a check. CI runs them with the removal checks.
- Ablation: with the monarch trigger's "if there is no monarch" condition removed, its test failed.
- Scripts were not run locally.

## Findings
1. CI failed one test on `3a5b0d5`: a made-up test card had a real card's name. The builder renamed it in `7358a19` before merge.

No Magic reading without an official ruling.

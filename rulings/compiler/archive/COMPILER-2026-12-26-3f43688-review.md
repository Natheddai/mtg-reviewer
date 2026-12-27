# Review: compiler PR 32, C16, Strionic Resonator and Wyll's Reversal (head `3f43688`, merge `4dacf87`)
Reviewer: Sonnet. Verdict: **approved**, no fix. CI on the head: test 3.10/3.13, corpus-line, lint all success.

Numbers: decks **Dain 76/79, Frodo 75→76/76, Samurai 72/73, Vrondiss 75→76/77** (300/305, as the ruling expected). Corpus **4498→4501**/32502, precon 174/652, own 273→275/280. No supported card lost.

## Checked
- Both cards' compiled JSON against the engine's `src/MtgEngine.Tests/data/shapes/stackcopy-*.json`: same, except Wyll's `id` (the compiler's naming) and empty `abilities`/`colorIdentity` fields. This covers the examples the builder did not have.
- Card text and Wizards rulings against the scripts (3 and 7): each risk in the ruling has a check. Run locally: all pass, and both fail with the ability or spell removed.
- Ablation: with Wyll's second row starting at 16, one unit test and one card script failed.
- Vendored checker, manifest, schema and README are byte-identical to `relay/` (0.3.79). Card status: exactly three cards became supported.
- Deflecting Swat (not a deck card): reads both sentences, with the free cast while you control a commander. Not played.
- The forms are general: cost, die sides and row bounds come from the text.

## Findings
1. The checker was not run on a hand-written DSL before the reader (ruling, C3/C4). No effect here: the output matches the engine's own files.
2. The engine's shape examples sit outside `contract/`, so no relay carries them. C17's ruling is amended to say so.

No Magic reading without an official ruling.

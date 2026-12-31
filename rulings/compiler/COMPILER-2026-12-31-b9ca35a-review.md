# Compiler review: groundwork for more cards (0.3.86, PR 39)

Verdict: approve. Head `b9ca35a`, merged as `646e25b`. Ruling: `COMPILER-2026-12-31-groundwork.md`.

4527 to **4528** supported cards of 32,502, none lost; the one change is Battle-Mad Ronin. Precon 175/652, own 278/280, decks unchanged (303/305).

## Checked
- CI green on the head (tests on 3.10 and 3.13, corpus-line, lint); no new warnings. CI counts 4,528 cards itself, and 3,261 tests against 3,250 on `main`. `corpus-line` takes 17 minutes of its 35.
- **No card changed.** `tools/compare_cards.py`, run here between `main`, the re-pin commit and the head: 0 of 32,502 cards differ, 27 seconds a run.
- **The comparison notices a change.** One number changed in a reader: 127 cards named. One of the engine's rules switched off in a scratch copy: the 2 cards whose verdict it decides named.
- **The split only moves code.** My own comparison of every function, method, table and constant in `mtg_compiler/` and `tools/`, as syntax trees: nothing gone, nothing new, except `_cast_ways` and `_modes`, which each gained one import. No method stands in two parts, no module uses a name it lacks, and no test replaces a name in a file it moved out of.
- **Text check:** old and new give the same answer, problems included, for all 4,755 compiled cards (4,748 match; 7 flagged, the same 7). The six files import the standard library and each other only, and the independence test finds them by name pattern, so a seventh is covered too.
- **Tests:** no test file or test removed; the three changed ones follow the pin or now read every part.
- **Battle-Mad Ronin** against its print: 1/1 for {1}{R}, bushido 2, attacks each combat if able. Right (702.45a).
- Checker, manifest and contract sums against `relay/engine-checkcard-0.3.86/` and `relay/engine-contract-0.3.86/`: identical. The manifests differ only in the version.
- `CLAUDE.md`: the long-tail line as ruled; no other rule lost.

## Who else takes the text checker
Nobody runs it outside the compiler. `relay/card-check/` is the user's original single file, kept as given: the compiler's copy left it behind long ago, and nothing reads the folder. If the checker is ever relayed, it is `render_check.py` with the five `render_*.py` beside it.

## Findings (none blocks)
1. `pattern_table.py` is 55 of 60 KB, and the order of its rows matters. The next ruling now says: no new rows there.
2. The comparison leaves out the engine checker, as its text says. A slice still needs `corpus_line.py` for the count.
3. For the engine: `contract/schema/COMPILER_README.md` in the 0.3.86 contract still says 0.3.83 in its title. Text only.

## Not checked
- The play scripts and the full run with the checker: CI ran them on this head, I didn't run them again.

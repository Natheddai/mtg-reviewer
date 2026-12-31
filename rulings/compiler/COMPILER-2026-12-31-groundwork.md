# Compiler ruling: groundwork for more cards

Date: 2026-12-31 · **Builder model: Sonnet. Reviewer model: Sonnet.** One slice, one session.
Advances: ROADMAP "Later" 1, More cards. No walkthrough. `CHECKLIST.md` (this folder) applies.

**In plain terms:** the compiler's few very big files are split so that later sessions read less, and it moves to the newest engine. No card changes except one that the newer engine check allows. Cost: one build and one review. What could go wrong: a split that quietly changes a card, so every one of the 32,502 cards is compared before and after. Nothing is needed from you.

**Hard limits (user, 2026-12-31):** no supported card is lost, games get no slower, bugs the user reports come first.

## 1. Re-pin, as its own commit
Engine 0.3.86 from `relay/engine-contract-0.3.86/` and `relay/engine-checkcard-0.3.86/` (a newer pair, if `relay/` has one). The manifest differs only in its version number. Expected: Battle-Mad Ronin becomes supported (O-36), nothing lost, 4528 cards. Name every other change with its reason.

## 2. A quick all-card comparison
A tool that compiles every card in the pool **without** the checker and compares the result (card data, unread phrases, verdict) with a saved run or another checkout: prints the number of cards that differ and the first names. It takes about 20 seconds with four processes, against 20 minutes and more for `corpus_line.py`. Every later slice uses it, so it goes in CLAUDE.md's commands.

## 3. The split
| File | Now | What dominates |
|---|---:|---|
| `mtg_compiler/oracle_v06.py` | 229 KB | one class, `ManifestOracle` (214 KB) |
| `mtg_compiler/patterns.py` | 133 KB | pattern tables, costs, `build_from_match` |
| `tools/render_check.py` | 116 KB | one file by design: imports nothing from the compiler |
| `mtg_compiler/roundtrip_v06.py` | 62 KB | |

- Done when no Python file in `mtg_compiler/` or `tools/` is over 60 KB. Split along what a part reads or checks (targets, costs, triggers, amounts, statics, card level), each file named after that.
- Move code, don't improve it. Public names stay importable from where tests and tools take them today.
- `render_check` stays independent of the compiler (a test holds this) and can still be relayed; if it becomes a folder, say so in the report.
- The `batch2.py` to `batch14.py` files stay. No new reader goes into them.
- `docs/CODE_MAP.md`, 4 KB at most: one line per module, what it reads, so that a builder opens one file and not ten.

**Byte-identical:** after the re-pin commit, the split changes nothing in `output/v06/`, `card-status.tsv`, the decks, or any card in the comparison of point 2 (zero differ). Tests move only with the code they test; none is dropped, count before and after in the report.

## 4. CLAUDE.md
Replace the "Long-tail order" line with:

> - Long-tail order: the mechanic bucket that finishes the most cards first, whatever deck they are in (user, 2026-12-31). Rank from the newest `card-status.tsv`; the ruling names the bucket. Only shapes the manifest has; the rest go in the report as engine asks with card counts.

Add the comparison tool to its commands. Keep the file within its limits (`docs-lint`).

## Not in this slice
New cards, new readers, a changed output form (`notes/schema-review-2026-12-31.md` in mtg-reviewer says who changes those, and when).

## Done when
Points 1 to 4 hold, CI is green, and the report gives the largest file before and after, test counts, and the time of the comparison tool.

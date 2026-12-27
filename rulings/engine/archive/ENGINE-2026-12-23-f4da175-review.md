# Engine review — E7a triggers and abilities, PR 29 head `f4da175` (0.3.53, DSL v0.36, PlayerApi 1.9.0 unchanged)

Date: 2026-12-23. **Builder model: Opus. Reviewer model: Opus** (as `ENGINE-2026-12-23-e7a-triggers-abilities.md` names). Read: the ruling, the whole `src/MtgEngine` and `CheckCard.cs` diff, `BatchE7aTests.cs`, the manifest oracle diff, D87, the report.

**In plain terms:** ten more deck cards work in the engine: Path to Exile, Sword of Fire and Ice, Hero's Blade, Hammer of Nazahn, Imperial Subduer, Kitsune Dawnblade, Selfless Samurai, The Lonely Mountain, Abandoned Air Temple and Chain Reaction. The deck counts go up when the compiler half (C8b) lands. Nothing is needed from the user.

**Verdict: approved.** CI on the head: `test` success twice (runs 51230384621 push, 51230455645 pull_request; full suite + 1000-game fuzz), `dist-check` ×2, `lint` ×2: https://github.com/Natheddai/mtg-engine/actions/runs/51230384621 . **Merged by this review thread** 2026-12-23 03:33 UTC (merge commit `3f9ea50`, tree equal to `f4da175`). Relay `engine-contract-0.3.53/` and `engine-checkcard-0.3.53/` added; `0.3.51/` stays until C8a merges.

## Checked
- **Commits:** ruling verbatim first (`ddbbe21`, byte-equal); code to `e19ac35`; dist, report and HANDOFF in `f4da175`. Both `dist/` hash lists check. Schema diff: one enum value, minor. Capabilities diff: only what the ruling asked for.
- **Row 1, 2 (701.3a-b, 301.5c, 400.7):** the attach is probed before anyone is asked, through `ResolveAttach` only (I20). A gone creature or gone Equipment: no question, nothing moves (Hero's Blade 2020-11-10). One trigger per Equipment (603.2c; Hammer 2020-08-07).
- **Row 3, 4 (603.3d, 608.2b, 115.1d):** one target chosen as the trigger goes on the stack, rechecked once before the list runs; illegal means no damage and no card (Sword 2020-08-07). "May" is asked on resolution (603.5, 608.2d).
- **Row 5 (602.2b, 115.1c):** target chosen before the sacrifice; "another" reads the source object.
- **Row 6, 7, 8:** token by the ability's controller (111.1), sorcery timing and own reduction; group read on resolution (608.2f); X counted once, damage at once (608.2h, 120.3; Chain Reaction 2010-03-01).
- **Row 9 (608.2h, 701.23):** last-known controller asked and searching, no new pause; declining doesn't shuffle (Path 2026-01-27); no other seat gets a request or sees that library.
- **F1, F3** fixed with ablations. The copy of a lord is judged by its selector, and a plain creature must still stay out.
- **Reviewer's own runs** (built from the head): all 19 `Test_E7a_*` pass. Added in a scratch copy: "another target creature" in a trigger never offers its source; Path on your own token asks you, its last controller, though the token is gone; Hero's Blade gone before resolution asks nobody: all pass. Code ablation (the caster searches instead of the target's controller) fails the Path test.
- **Checker 0.3.53 on whole cards:** Abandoned Air Temple and The Lonely Mountain with all their text pass, and so do 17 other probe cards using the new shapes (pump, minus, keyword, counters, tap, damage to an opponent, tokens for mana or sacrifice, a filtered activated target). The four relayed decks (`compiler-decks-6932ea9`) give the same verdicts on 0.3.52 and 0.3.53.
- **Generality:** the shapes take any selector the manifest lists; no card names (I9). Limits are declared in D87.

## Findings (none blocks)
- **F1 (engine, carried to E8a as an optional row, built before its row 10):** a triggered list takes one effect on its chosen target, so "target creature gets +1/+1 **and gains** trample until end of turn" is refused. Let several listed effects name the same single target, as spell lists already do (`effectLists.sameTargetSince`); two different targets stay refused. 20 cards have it as their only blocker. CR 608.2c, 611.2a. If E8a is long, leave it and say so.
- **F2 (manifest oracle, older than this slice, found by the builder):** it accepts a search filter whose `of` isn't `card`, a search with no destination, and a protection grant with no `from`; the loader refuses all three. Carried to E8a: fix in `ManifestOracle.cs` and drop `OlderGaps` from the mutation test.
- **F3 (test data, trivial):** `e7a-imperial-subduer.json` says 2/3; the card is 3/2. Fix when the file is next touched.
- **Fuzz:** no new arm, so the 1000 games don't reach these shapes. The scenario tests cover them; add one arm when a slice next touches the fuzz pool.
- **Play, at its next re-pin:** bots must answer an `OptionalEffectRequest` and a `SearchLibraryRequest` caused by an opponent's spell.

## Next
- **E7b** merges `main` now, finishes the shared files (0.3.54, DSL v0.37, D88) and opens its PR.
- **C8b** (`COMPILER-2026-12-23-c8b-repin-0.3.53.md`) after C8a merges.

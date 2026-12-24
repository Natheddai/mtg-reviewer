# Review — E9b (engine PR 34, head `8fb1b03`): approved

Date: 2026-12-23 · Reviewer: Opus, one fresh session. Merged as `9ddf0c8`; CI green on the head's pull_request run: 1448 of 1448 tests, all 1,000 games, combined floors pass, 32 min.
Ruling: `ENGINE-2026-12-23-e9b-triggers-mass-effects.md`; walkthrough review `ENGINE-2026-12-23-e9b-walkthrough-review.md`. Engine 0.3.58, DSL v0.41, D92, PlayerApi 1.14.0.

**In plain terms:** the engine can now play six more deck cards: Ori and Hammers of Moradin (Dain); Auron, Michiko Konda, Oathkeeper and Karn's Bastion (Slow Samurai). With E9a's seven, thirteen cards count in the deck lines once the compiler half (C9a) lands.

## Holds up
- **The merge slip (`45c973f`):** the fix is real and guarded. Putting the fault back makes `Test_E9b_Mutations_LoaderAgreesWithTheManifestOracle` fail (Oathkeeper without its equip cost: the loader refuses, the oracle accepts).
- **No test lost:** 1,448 test names at the head, 1,408 on `main`; none removed. Changed expectations are version strings only.
- **The faster CI (`1f6c36a`):** the "was reached" and "was played" floors are checked once, on the added totals of all four jobs, and only if every seed 0–999 is there exactly once. The `test` job compares the full test list with what ran, and fails if any job failed. The 180 s limit is now a warning.
- **The enlarged random-game decks** add copies and lands; no floor was lowered.
- The six shape files match the stored card data in cost, types, size and abilities.
- Run here at the head: the E9b, E9a, E8b and E7a test classes (100 tests), all passed; the checksums of `dist/` are right.
- Six more tests written for this review pass: `notes/e9b-review-probes.cs.txt`.

## Findings (none blocks)
1. Four cases the ruling lists were neither tested nor reported as skipped: Auron shrinking later, a token exiled by Auron, Hammers with no target at all, Michiko with prevented damage. The review's tests cover them; to E10, step 4.6.
2. Ori's own rulings (2026-06-29) agree with the code, but the tests cite another card's ruling of 2024-11-08. To E10.
3. Declared limits, unchanged: ward is a cost, not a trigger (`notes/ward-gap.md`); Hammers makes no myriad copies once it has left the battlefield, though it should as it last existed (608.2h, 702.116a); no preview test per card; row 12 of the ruling not built.
4. Narrow shapes to generalise when next touched: "for each opponent, up to one target" only taps creatures; put counters, then exile, is one fixed shape; `proliferate` works only in an activated ability (the one listed blocker of 37 cards outside the decks).
5. The engine's `CLAUDE.md` step 4 still describes CI on branch pushes. To the code-map slice, with the GitHub plugin lines.

## Not checked
`CheckCard.cs` beyond its diff, the v0.41 schema file and the contract's oracle copy were not read line by line. The 1,000 games were not rerun here; CI covers them. The optional T7 cases were not done by the builder.

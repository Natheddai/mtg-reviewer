# Review: engine PR 58, Sagas and Summon: Yojimbo (head `bf1c1c4`)

**Verdict: approved and merged** (merge `6b30ecf`), no fix round. Date: 2026-12-26. Reviewer: Opus, one session (MtG Builder), which did not build it. Ruling: `ENGINE-2026-12-25-classes-dice-sagas.md`, row 4, whole. Engine 0.3.81, DSL v0.49 (still open, added to), D118, PlayerApi 1.35.0; O-85 opened.
CI, all jobs green on the head, the whole suite and the 1,000 random games included: https://github.com/Natheddai/mtg-engine/actions/runs/51918096329

**In plain terms:** Summon: Yojimbo works, all four chapters, and so does any Saga whose chapters say things the engine already knows.

## Checked
- The whole `src/MtgEngine` diff against the ruling, the invariants and the rules (715, 505.4, 704.5s), with the report, the tests and the 11 Wizards rulings on the card. No defect found.
- On a Release build of the head: `SagaTests`, 25 pass.
- One part of the code taken out: without the search for chapters on a new token (`DetectTokenEntryTriggers`), `Test_TokenCopy` fails, as it should.
- **Two cases no test has, played here:** a Clone of Yojimbo, plain and with two +1/+1 counters. Each entered with one lore counter, triggered chapters I to IV over its own turns and was then sacrificed. A Saga returned together with others was checked by reading only.
- **The one line changed after the builder's full run** (the sacrifice check skips permanents without counters): it can't change a result, because lore counters are among those counters and a Saga needs at least one to be over. Without the line the 25 tests pass too. CI ran the suite and all 1,000 games on the final code.
- **CI on `main` at `f1d1ecc`** (the merge of PR 57): the builder's session check found no test run. There is one, and it is green; its last job ended 06:58 UTC. `main` needs no new run.
- **Not checked here:** the same verdicts and texts for 4,724 cards, the memory number (+0.07%) and the report's six ablations. These are the builder's word.

## Findings
None that need work.

## For the compiler (Builder)
`COMPILER_README.md`, "Engine 0.3.81"; ruling `COMPILER-2026-12-26-yojimbo-lorehold.md` (C18), with slice 12's card.

## For Play
No new question. `SeatView.AttackTaxes` says what attacking a player costs; lore counters show among the permanent's counters.

## Next
**Slice 12:** Lorehold Archivist, `ENGINE-2026-12-26-prepared.md`, checked again at 0.3.81.

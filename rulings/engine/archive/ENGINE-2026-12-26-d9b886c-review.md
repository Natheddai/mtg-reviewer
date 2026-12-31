# Review: engine PR 57, Chaos Dragon and the wording (head `d9b886c`)

**Verdict: approved and merged** (merge `f1d1ecc`), no fix round. Date: 2026-12-26. Reviewer: Opus, one session (MtG Builder), which did not build it. Ruling: `ENGINE-2026-12-26-chaos-dragon-wording.md`, whole. Engine 0.3.80, DSL v0.49 (v0.48 frozen), D117, PlayerApi 1.34.0; O-84 opened.
CI, all jobs green on the head, the whole suite and the 1,000 random games included: https://github.com/Natheddai/mtg-engine/actions/runs/51906461439

**In plain terms:** Chaos Dragon works: it must attack, and it can't attack the opponents who rolled highest. Forty cards read better when you choose a target.

## Checked
- The whole `src/MtgEngine` diff against the ruling, the invariants and the rules, with D117 and the report. No defect found.
- On a Release build of the head: `AttackDutyTests` 11, `NamedObjectsTextTests` 4, `AttackLimitTests` 3, `GoadTests` 8, `CardTextCoverage` 4, all pass.
- Two parts of the code taken out, one at a time. Without the limit at a planeswalker (`EngineGoad.cs`), `Test_AttackLimit_Goad` fails, as it should. The other is the finding below.
- **Not checked here:** that the 4,495 supported cards have the same verdicts, that exactly 40 texts changed, the memory number (+0.07%, limit 0.5%) and the report's five ablations. These are the builder's word.

## Found, doesn't stop the merge
1. **A missing test.** When a creature may not attack one opponent and attacks cost mana, the engine lines the prices up again with the opponents left (`LegalAttackers`, `Engine.cs`). The code is right, but without that line none of the 26 tests of these classes fails (the rest of the suite was not run without it). The test is now in slice 11 (Yojimbo's tax is the place for it).
2. `docs/BLOCK_MAP.md` still describes engine 0.3.38. Not this slice's fault; nothing reads it for a decision.

## The case the report calls uncertain (508.1d)
Two creatures must attack. Attacking any player costs mana; only a planeswalker that a single creature may attack (The Eternal Wanderer) is free. If you pay to attack a player with the first, may the second stay home? The engine says yes; this slice didn't change that.
**The rules don't settle it.** 508.1d counts the requirements that can be obeyed and says nobody must pay, but not whether paying for one creature frees a place for another. The Wizards ruling on Summon: Yojimbo (2025-06-06) lets a creature stay home only while there is nothing else it could attack for free, which points the other way. **For the user to judge.** Recommended: leave it; it needs a tax on every opponent, that planeswalker and several forced attackers at once.
**Decided by the user, 2026-12-31: the second must attack.** Low priority: fix it in the next engine slice that touches attacking, not as a slice of its own (R-13, engine O-84). Test both, each with two creatures that must attack, a cost to attack any player, and The Eternal Wanderer free to attack:
1. The first attacks a player and its cost is paid: the second must attack The Eternal Wanderer. A declaration that leaves it home is rejected.
2. The first attacks The Eternal Wanderer for free: the second may stay home, because it would have to pay.

## For the compiler (Builder)
`COMPILER_README.md`, "Engine 0.3.80"; ruling `COMPILER-2026-12-26-chaos-dragon.md` (C17).

## For Play
Nothing must change. Each creature is offered only the places it may attack (`AttackerOption`); take the places and prices from there, not from a common list.

## Next
**Slice 11:** Summon: Yojimbo, row 4 of `ENGINE-2026-12-25-classes-dice-sagas.md`, checked again at 0.3.80. **Slice 12:** Lorehold Archivist, `ENGINE-2026-12-26-prepared.md`.

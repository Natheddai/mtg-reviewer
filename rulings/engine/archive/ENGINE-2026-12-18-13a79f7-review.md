# Engine review — E5b part 1, PR 20 head `13a79f7` (0.3.45)

**Verdict: approved; merged as `c1516b5` with a "Reviewer approved: ..." title (rule 10).** CI green on `13a79f7`: `ci` push and pull_request runs, docs-lint.

## Walkthrough go-ahead (recorded here, one commit per slice)
`77f47a2` (2026-12-18 08:10 UTC): go-ahead with two additions. Q1: X waits for the cost work in E7a. Q2 (Takeno): no Wizards
ruling found (rulings bulk 2026-11-13 has none); summing every bushido instance is a declared approximation (D80); 702.45b.
Q3 (Swords to Plowshares): level 2, Wizards ruling 2022-12-08 "Use the power of the creature from when it was last on the
battlefield to determine how much life is gained."; the controller is read as it last existed (608.2h). Q4: level 1, CR
118.12 ("checks whether the player chose to pay an optional cost or started to pay a mandatory cost, regardless of what
events actually occurred"). Additions: an optional action that can't be done when reached counts as not done (118.12's
Standstill example, 608.2d), with a test; each deferred card listed in HANDOFF with its slice.

## Checked
- Gate 1 1193/1193 and 1,000 fuzz games, gate 2 0 warnings; fuzz digest equals 0.3.44's byte for byte (no fuzz pool change).
- Schema v0.29 minor (schema-diff: 0 breaking); `contract/examples-v06/*` changed only in `schemaVersion` (not frozen);
  capabilities diff as reported. CI `timeout-minutes` 45 → 75. O-51 holds D79's limits. D80 (Takeno). INT-48, INT-49 recorded.
- Ablations fail their tests: static count cached, keyword value first-only, the three checker fixes, Reliquary Tower.
- HANDOFF lists every deferred card with its slice (E6a, E7a, E8) and part 2's scope.
- Own bugs F1 (Opal-Eye probe read a sacrificed token) and F2 (version strings) reported and fixed.

## Accepted deviation
`replacementSource` (new manifest key listing `colors`) instead of `colors` in `amountSource`: Torbran's colour is read by the
damage replacement's `source`, not by the watcher that `amountSource` describes. Sound; the compiler reads `replacementSource`
for Torbran in C5.

## Carried to part 2
The walkthrough promised an ablation "affected read from printed subtypes" and a test that a creature gaining Samurai from a
layer-4 effect is affected (I21). Neither is in part 1's tests. Part 2 adds both, plus the Q4 "can't be done" test.

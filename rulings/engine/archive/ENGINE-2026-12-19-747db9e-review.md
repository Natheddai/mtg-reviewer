# Engine review — E6b build, PR 27 head `747db9e` (0.3.51, DSL v0.35, PlayerApi 1.9.0 unchanged)

Date: 2026-12-19. **Builder model: Opus. Reviewer model: Opus** (as `ENGINE-2026-12-19-batch6b.md` names). Reviewed against that ruling, the walkthrough review `ENGINE-2026-12-19-61333c5-walkthrough-review.md`, milestone 3 plan row E6b and the CR (`docs/cr/MagicCompRules_20261106.txt` in the engine). Read: the diff (`origin/main...747db9e`, 98 files), `EngineBatch6b.cs` in full, `Batch6bTests.cs` (13 tests), the six `data/shapes/b6b-*.json` files, INT-50..54, D86, CHANGELOG, HANDOFF, report `reports/2026-12-19-8e694e9.md`.

**In plain terms:** "until end of turn" spells (Heroic Intervention, Loran's Escape, Blacksmith's Skill, Call to Glory, Rile) and Strength-Testing Hammer's d6 now work as general rules, and dice results tables (Component Pouch style) are in. Six deck cards pass the engine's checker; they reach the decks when the compiler re-pins (C6). Nothing is needed from the user.

**Verdict: approved.** CI green on the head; **merged by this review thread** at 2026-12-19 ~14:26 UTC (merge commit `32aaa89`, tree equal to `747db9e`), after the review below.

## Checked
- **Commits:** walkthrough review committed verbatim (`cdc8f12`, byte-equal to mtg-reviewer `main`); code `8e694e9`; `dist/` from it (`fe2c75e`, only `dist/`); report + HANDOFF (`747db9e`).
- **CI on `747db9e`:** `test` success (runs 50493478028 and 50493460873, push and pull_request), `dist-check` success ×2, `lint` success ×2. https://github.com/Natheddai/mtg-engine/actions/runs/50493478028
- **611.2c (affected set fixed):** group matched once at resolution; `Test_B6b_Group_LockedAtResolution_LaterArrivalAndStolenUnaffected` + ablation `TestGroupReadLive`. G3 pinned (`Test_B6b_G3_CallToGlory_SamuraiLosesSubtype_KeepsBonus`).
- **514.2:** `Test_B6b_UntilEndOfTurn_EndsAtCleanup` + ablation `NoExpiry`.
- **613.7 / 613.7e:** `Test_B6b_Layer7c_SpellAndStaticPump_TimestampOrder_BothWays` checks the layer module's order both ways (static attached first; spell first then Equipment moved, its timestamp the attachment) and the P/T; ablation reverses the order. Layer logic stays in `EffectHooks` (I11).
- **608.2c (`if` read when reached):** Blacksmith's Skill on an artifact creature, a noncreature artifact, and a creature made an artifact after casting (Wizards ruling 2021-06-18, level 2); ablation `IfIgnored`.
- **Rile (608.2b, 704.3):** prevented damage still grants trample; illegal target → no draw.
- **706.2, 706.3a, 608.2h:** row boundaries (ablation off-by-one), pause inside a row resumes the same row (D86, I18; ablation splice dropped), "X is the result" reads the final result (stubbed modifier; ablation natural face).
- **Hammer, 608.2h (Q1):** `compare` with last-known power when the creature left (INT-53, level 1); ablation `NoLastKnown` gives no draw. Shape matches the oracle ("greatest power or is tied … among creatures on the battlefield").
- **G1:** computed scry count asks for that many cards. **G2:** built as a word, general form published as the shorthand `{of: permanent, anyTypes: [Artifact, Creature], mode: target}`; accepted (spell `targets` is a word enum today). Added to the special-cases list in `REVIEWER_STATUS.md`.
- **Schema / contract:** DSL v0.35 additions only, schema-diff v0.34→v0.35 minor, versionOk (I13); manifest generated (I12); `examples-v06/` restamped only (schemaVersion line). No PlayerApi change: Play has nothing new to answer at its next re-pin.
- **Fuzz digest** byte-identical to 0.3.50 (no fuzz-pool card uses a new shape). Gate 1 1261/1261, gate 2 builds (report).
- **Report** has the corpus line, deck line and "Magic scenarios to check".

## Findings (none blocking; carry into the next engine slice)
- **H1 (test gap):** no test has the Hammer's compare come out false while the creature is still on the battlefield (a bigger creature elsewhere → no draw). A `compare` that always held would pass both Hammer tests. Add it.
- **H2 (report):** the ruling asked for the CI link; the report says "see the PR". Recorded above; next report gives the link (START §9).
- G2's `targetArtifactOrCreature` joins the special cases to generalise when spell targets become selectors.

## Relay
`relay/engine-contract-0.3.51/` (git archive `32aaa89` contract, capabilities renamed) and `relay/engine-checkcard-0.3.51/` (dist copied byte-for-byte, SHA256SUMS checked); 0.3.50 folders removed (0.3.46 stays: the compiler's pin).

## Next
C6, compiler batch 6 (Sonnet; review Sonnet): re-pin to engine 0.3.51 (`relay/engine-contract-0.3.51/`, `relay/engine-checkcard-0.3.51/`), regenerate, report the coverage delta. Ruling to write.

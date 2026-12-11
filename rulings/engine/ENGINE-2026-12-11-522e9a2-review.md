# Engine review — PR 11 (`522e9a2`): 0.3.36, card batch 1 (Equipment and keyword grants) — **approved**, merged `f8029c7`

Date: 2026-12-11 · Reviewer model: Opus · Builder model ruled: Opus (built on Opus) · Ruling built: `ENGINE-2026-12-11-3e2c7b6.md` (walkthrough + changes 1–9) · Roadmap: milestone 3, `notes/card-push-plan.md` batch 1; REVIEWER_STATUS Next item 1.

**In plain terms:** approved and merged. The engine can now play protection, shroud, landwalk, "can't be blocked", ward handed out by Equipment, "as long as" conditions, Anger working from the graveyard, "Equip legendary / commander / Human", Equipment that hands a creature a whole ability, and triggers that buff the creature they name. 19 of the 21 batch cards have their shapes; they count for your decks once the compiler half (started now) writes them. Nothing is needed from you.

## What was checked (one batch review, START §3)
- **Commits:** `3ad06a8` ruling verbatim (equals `main`), parts 1–5 (`55922de`, `d12e1e4`, `ad02546`, `e7b0f07`, `14b6279`), `c517cff` completion, `36388e9` dist (changes nothing outside `dist/` against `c517cff`), `522e9a2` report + HANDOFF.
- **Code read:** `WhyUntargetable` (shroud 702.18a, hexproof by the host's derived controller 702.11b/I23, protection 702.16b) on every target path (spells, activated incl. equip, triggered placement and 608.2b recheck); `WhyCantBlock` (one block-legality function: flying, can't be blocked, landwalk 702.14c, protection 702.16f; declaration only, 509.1); protection's damage prevention as a rules-made prevention entry ordered by 616.1 (702.16e); 702.16d in `LegalEquipHost` (704.5n fall-off); `GrantedAbilitiesOf` (layer 6 in timestamp order, a later "lose all abilities" removes a grant, an earlier one doesn't, 613.7); granted activated abilities resolve from the granting definition after the grant ends (113.7a); static `while` evaluator; graveyard statics start/stop on the zone move (113.6b, 400.7).
- **Rules (vendored CR 2026-11-06):** 109.5 read in full: "For a static ability, this is the current controller of the object it's on" and the owner when it has no controller. **The builder's 109.5 fix is right:** a static's "you" is the source's controller (owner in a graveyard, `SourceYou`), not the affected creature's. Also 601.2g, 602.2b, 613.1f, 613.7, 616.1, 702.16e/f, 702.18a, 702.21a.
- **Version gates:** reviewer scratch test (not committed) loaded all 38 batch-1 test cards at `schemaVersion` 0.24. Every card using a v0.25 shape is refused by name (`from`, `walk`, `cost`, `zone`, `ability`, `target` on equip, `host`, `turn` in `while`, `self` at `staticAffected`, triggered `grantKeyword`, the attach-then-grant shape); the ones that still load use only v0.24 shapes. Contract `capabilities` diff 0.3.35 → 0.3.36 read in full: additive, each new shape with its `since` 0.25.
- **Reviewer ablations (source edits, reverted; 51/51 `Test_B1_` pass on the head):** removing the protection check in `TriggerTargetMatches` → `Test_B1_Protection_TriggeredTarget_PlacementAndRecheck` fails "expected <89> actual <88> 603.3d"; reading `while` "you" as the affected creature's controller → `Test_B1_While_YouIsTheSourcesController` fails "expected <(3, 3)> actual <(2, 2)>"; ignoring a later `removeAllAbilities` in `GrantedAbilitiesOf` → `Test_B1_Granted_LoseAllAbilities_ByTimestamp` fails "expected <0> actual <1>". The builder's ablations (report) cover the rest.
- **Fuzz seed 715 (reviewer run of that seed with both ward guards logged):** the one non-batch game that changed is a printed-ward creature (`t_hum`) under a "lose all abilities" effect. The old fuzz-bot guard read the printed `WardCost`; `EffectiveWard` correctly says it has no ward (613.1f). So the cause is the guard reading layer 6, **not granted ward** as the report says. The conclusion stands: test code only, engine behaviour on that game unchanged (the builder's revert reproduced the old digest).
- **`dist/`:** both `SHA256SUMS` check (README included); `MtgEngine.dll` `6f460a6c…19ca` identical in both. Relayed below.

## Answers to the builder's questions
1. **109.5:** correct (above). INT-21..23 match the Wizards rulings the walkthrough ruling named.
2. **Version gates:** complete for the batch's shapes (above).
3. **Fuzz diff:** accepted, with the corrected cause for seed 715.
4. **PlayerApi:** **1.1.1**. PLAYER_API.md's own rule: a fix that leaves every member's shape and meaning unchanged is a patch, and F3 is a fix (601.2g through 602.2b for untargeted activations) whose behaviour a client can see (a `ManaSourcesRequest` where it used to get a rejection). Bump it in the next engine build, not a fix-up PR: nothing consumes 0.3.36's player yet (Play pins 0.3.35 and no new Play build is asked for), so Play's next re-pin sees 1.1.1 or later.

## Findings (none blocks; they go into the batch 2 ruling)
- **H1** PlayerApi 1.1.1 with the next build (above), CHANGELOG line saying F3 shipped in 0.3.36.
- **H2** Report wording for seed 715 (above); nothing to change in code.
- **H3** `shroud` and `cant_be_blocked` were added to the keyword values without a `valuesSince`, so a v0.24 file naming them now loads as supported. Not an I13 break (keywords on statics and tokens are free strings in the schema), and the compiler stamps 0.25; record it as the policy for plain keyword names in DECISIONS, or gate them like `landwalk`/`protection`.
- **H4** The `host` condition reads the host's printed types and supertypes (declared in a code comment). Right today (no layer changes supertypes); a host condition naming a type that an effect adds or removes would read the printed one. Record it as an open item.
- **H5** Gate 1 was not re-run after the last one-test change; CI on the head (both `test` runs green) is the evidence, accepted.

## CI on `522e9a2`
`test` success on both runs (completed 06:51:55Z and 06:52:04Z), `lint` success on both; nothing failed.

## Merge and next
**Merged by this review thread** as `f8029c7` (merge commit, guarded on head `522e9a2`; tree equal), under the standing merge rule. Relayed `engine-player-0.3.36`, `engine-checkcard-0.3.36`, `engine-contract-0.3.36` from `f8029c7`. Next: the compiler half of batch 1 (`COMPILER-2026-12-11-f8029c7-batch1.md`), then one compiler review; then batch 2.

## Magic scenarios to check (from the report, confirmed by the tests)
1. Lightning Greaves on a creature that entered this turn: it can attack, nobody can target it, and moving the Greaves off removes both.
2. Akroma's Memorial: an opponent's red removal can't target your creatures, a black creature can't block them, a red Equipment on one of them falls off.
3. Commander's Plate on Dáin: protection from each colour outside the Plate controller's commander's colour identity; a colourless commander gives all five.
4. Anger in your graveyard with a Mountain out: your creatures have haste; no Mountain, no haste.
5. Mirror Shield's creature blocked by a deathtouch creature: that blocker is destroyed; a blocker without deathtouch isn't.

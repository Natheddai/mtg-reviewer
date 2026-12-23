# Review — E8a (engine PR 31, head `b87e790`): approved

Date: 2026-12-23 · Reviewer: Opus, five sessions (the reading was split under the 150k cap). Merged as `5e743f6`; CI: at `b87e790` the pull-request run passed; the push run was cancelled at the 75-minute limit twice, with no failure. `788f4ca` changes only that limit (75 to 120 minutes, one line in `ci.yml`), and both `test` runs are green on it, the head that was merged.
Ruling: `ENGINE-2026-12-23-e8a-storied-statics.md`. Engine 0.3.55, DSL v0.38, D89, PlayerApi 1.11.0. All nine cards built.

**In plain terms:** the engine can now play nine more deck cards (Fíli, Dáin, Thorin, Koll, Magda, Sigarda's Aid, Explore, Iron Hills Blacksmith, Bifur). They count in the deck lines once the compiler half (C8d) lands.

## Holds up
- Enduring story: starts at once, before a move's own triggers (702.195a, c). Extra land plays add up (305.2). Flash permission (601.3b).
- Bifur: one more trigger per matching static; delayed and reflexive triggers are not doubled (603.2d); each copy chooses its own targets (603.3d). A doubled ward is charged twice, which is right: ward is a triggered ability (702.21a).
- Koll returns only the card in the graveyard it went to (400.7e). Magda's five sacrifices are paid as one event (601.2h).
- **Crash fix in `LinkedReturnStep`:** sound, no walkthrough needed. The mark is cleared only after an exile link has ended, so the state has moved on and can't repeat (104.4b, INT-1). It changes no 616.1 choice. Its test runs both orders and replay.
- Random games: the played check is real. With the new cards left out, a rerun on the final code matched all 1,000 old game hashes. All 129 shape files validate against the 0.38 schema.

## Not checked
Most row tests in `BatchE8aRowTests.cs` were read by name only. The capabilities diff was only skimmed in part, against the report's list. CI's contract check covers that the file is generated from the tables, not that each entry is wanted.

## Findings (none blocks)
1. The player view shows the single ward cost under Bifur; it should read `WardPayment`. **E8b.**
2. "Played" counts a card being cast or entering, not its ability working, and Thorin's 2 may be one play. Count casts and ability uses separately. **E8b**, with its own pool cards.
3. The checker's F1 fix takes its number from the engine's own `StaticAmount`, so it can't catch a wrong count; tests with fixed numbers must (611.3a). **Next engine ruling.**
4. The checker's story-gate check can pass without testing anything when a bonus only affects other creatures. **Next engine ruling.**
5. No test changes anything between declaring attackers and paying Dáin's tax, so "locked in" (508.1h) is unproven. **E8b**, one test.
6. The JSON schema accepts Koll, Magda and Blacksmith at 0.37; only the checker refuses them. **Next engine ruling.**

Still open from before: F1 of `ENGINE-2026-12-23-f4da175-review.md` (a trigger giving one target +N/+N and a keyword).

## For E8b's finisher
- Pass `reflexive: true` on every "when you do" trigger, or Bifur doubles it (603.2d). Pass `lookBack` on new leaves or dies triggers.
- Queue triggers through `QueueTrigger` only.
- New token or zone-move paths must reach `DetectWatchers` or `CheckStory`.
- Keep `WardOf` reading `WardPayment`. A sacrifice count above 1 must be the ability's only cost.
- CI: the engine `test` job took 63 to 96 minutes here, and your cards add more. Its limit is now 120 minutes. Report how long your runs take, and raise the limit if they come near it; skip no tests.
- Take findings 1, 2 and 5. If one turns out not to be small, leave it and say so in the report.

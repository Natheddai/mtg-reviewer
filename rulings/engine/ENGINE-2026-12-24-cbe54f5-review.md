# Review: engine PR 35, code map and shorter routine (head `cbe54f5`)

**Verdict: approved and merged** (`943064d`). Ruling: the user's two messages of 2026-12-23 (22:34 and 22:35 UTC). Reviewer: Sonnet.

**Checked:** all of both messages' engine asks are there; the `.cs` changes are `// map:` comments only; CI green at the head (suite, surface, four games jobs, test, dist-check, lint); `code-map.py --check` passes, fails after a one-line shift in `EngineAttach.cs` and passes again; sampled entries (scry, proliferate, leavesGraveyard, extraTrigger, storied, menace, removeCounters) point to the right code; CLAUDE.md says CI runs on pull requests and pushes to `main` only and the plugin fallback is gone; the routine replaces steps, and CI still runs every check the builder no longer runs. "DSL 0.41 is frozen, E10 cuts 0.42" agrees with the C9a and E10 rulings.

**Not blocking, both put in E10:**
1. A map entry can miss the helper that does the work: `effect rollDice` lacks `RollDiceNow` (`EngineDice.cs`).
2. `session-check.sh` can say "success" when only `lint` ran.

**Skipped:** `update-contract.sh` was not run here (CI checks the copies).

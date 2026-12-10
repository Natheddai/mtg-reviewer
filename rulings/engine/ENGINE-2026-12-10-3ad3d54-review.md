# Engine verdict — PR 7 (`3ad3d54`): first-turn draw only skipped in two-player games — **approved**

Date: 2026-12-10 · No ruling (user request via the coordinator) · Reviewer model: Opus · Roadmap: rules correctness under milestone 3 (Commander is multiplayer; the four decks play four-player games).

**In plain terms:** in a four-player game the player who goes first now draws on their first turn, as the rules say. Before, they skipped it as in a one-on-one game, so they started a card behind. One-on-one games are unchanged. Play's four-player game records will change from turn 1 when Play next takes a new engine file. Nothing is needed from you.

## Verdict on engine PR 7 (branch `claude/project-thread-i660fe`, base `983853a` = `main`)
Commits: `a7b8ebf` code + tests, `159c725` `HANDOFF.md`, `3ad3d54` report. Tier T1 (one condition in the draw step; not a commit-path change).
- **Rules:** CR 103.8a (two-player: the player who plays first skips the draw step of their first turn), 103.8c (all other multiplayer games: no player skips it), read in the engine's vendored `docs/cr/MagicCompRules_*.txt`. 103.8b (Two-Headed Giant) is not a supported format; stated in the CHANGELOG, accepted.
- **Code:** `Engine.cs` draw step: `skipFirstDraw` now also needs `State.Players.Length == 2`. The report says seats never leave `State.Players`; checked: the only `Players.RemoveAt` in `Engine.cs` (lines 615/617) is a pending-damage list, not `State.Players`. On turn 1 the count is the starting count anyway. Correct.
- **Tests:** `Test_103_8a_TwoPlayer_FirstPlayerSkipsFirstDraw` (hand and library unchanged on turn 1) and `Test_103_8c_FourPlayer_NoPlayerSkipsFirstDraw` (player 0 draws one); both call `FuzzTests.ValidateState` and assert replay-from-log equality. Ablation (report): the 4-player test fails with the fix undone (`expected <32> actual <33>`); read against the test's assertion, consistent. Not re-run here (CI is the suite evidence).
- **Moved seeded tests:** `Test_CA_Dain_EachOpponentTakesTheDwarfCount` seed 9101 → 9111 (a 3-player setup that fetches Dain from the library; the extra draw put him in hand). Setup-only; the test still asserts the same outcome. `LeaveForced` gains a forced `AbilityManaPaymentRequest` setup (forest, mountain, `zorvax_harp`, which exists in `BCards`): random games had reached that kind only once before, so the forced setup is a firmer guarantee than before. Accepted.
- **Contract:** no version cut, capabilities unchanged, no decision ID used (D67 stays for the combat preview). Right: behaviour changed but no schema or vocabulary change (I13).
- **CI on `3ad3d54`:** `test` success twice (runs 148951431901, 148951370032), `lint` success twice; nothing failed. `a7b8ebf` and `159c725` have no check-runs (batched push).

### Findings
None blocking. Note for Play: 3+ player game logs change from turn 1 (one more `draw`); Play's pinned digests and records of 4-player games change at its next engine re-pin, and the first-turn card count in its 2026-12-10 playtest (seed 0) was one short for player 0.

## Follow-ups (for the status editor)
- Engine `main` after merge: PR 7 merged; ships in the next engine `dist/` (0.3.34).
- Play: at the re-pin to 0.3.34, expect 4-player record changes from turn 1; not a Play bug.

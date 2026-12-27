# Engine review — E5b part 2, PR 21 head `23b8f3c` (0.3.46)

**Verdict: approved; merged as `895c237` with a "Reviewer approved: ..." title (rule 10).** CI: on `7047dfb` the pull_request run failed only the schema check (the v0.30 schema still allowed only 0.29, so 62 card files were rejected; suite 1,206/1,206 and gate 2 passed). The builder fixed the version pattern in both schema copies (`b25945a`, report note `23b8f3c`); I read that diff (two lines and the note). CI on `23b8f3c`: test, dist-check and lint success; docs-lint success on push and pull_request.

Go-ahead: `ENGINE-2026-12-18-13a79f7-review.md` (walkthrough `77f47a2` plus the three added tests).

## Checked
- Gate 1 locally 1205/1206; the one failure was a version string in one test's expected message, fixed in the test only and
  that test re-run. The full suite on the final commit is CI's run (above). Gate 2 0 warnings. Fuzz digest equal to
  0.3.45's byte for byte (no fuzz pool change). Schema v0.30 minor, 0 breaking. PlayerApi unchanged; no Play re-pin needed.
- Cards: Swords to Plowshares (last-known power and controller, INT-48; illegal target does nothing, 608.2b), The Reaver
  Cleaver (that many Treasures; own bug F1 fixed and pinned), Scourge of Valkas, Warstorm Surge (last-known power), Dragon
  Tempest. Vrondiss loop: 20+ entries, clean end at 0 life, I22 grouping, replay equality.
- The three added tests: an optional action that can't be done counts as not done (CR 118.12, 608.2d; ablation
  `AskImpossible`); Takeno's bonus reaches a creature made a Samurai by a layer-4 `changeTypes` (ablation
  `TestAffectedPrintedSubtypes`); "if you do" and "if you don't" both ways (INT-49).
- Other ablations fail their tests: first effect only, `targetController` read live, `ifYouDid` ignored.
- Every batch-5 card left for later is in HANDOFF with its slice; O-31 closed and archived; D81.

## Accepted limits
"Or planeswalker" is accepted in the recipient selector but no planeswalker card loads yet, so only the player half can be
met. Effect lists are capped at 2. Both declared in D81.

## Stop
After this merge, all work stops for the user's reassessment (the user, 2026-12-18: "Run part 2 here, then stop for
reassessment by me."). Briefs for afterwards: `notes/claude-code-briefs.md`.

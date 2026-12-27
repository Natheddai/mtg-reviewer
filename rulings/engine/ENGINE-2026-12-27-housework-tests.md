# ENGINE-2026-12-27: housework slice 2, faster tests (engine, compiler, play)

**Plain words.** You get shorter test waits and cheaper slices, with tests catching the same mistakes as before. It costs one build and one review. The risk is losing a test that alone caught something; the proof below is there to stop that. Nothing is needed from you now; after it merges you are asked about git history (back up first).

Roadmap item: milestone 4, slice 2. **Builder: Sonnet. Reviewer: Sonnet.** One session, one branch name in each repo, one pull request per repo that changes. No walkthrough. One ruling covers all three repos.

## Goal
Cut the time and cost of the slowest test work by removing or shortening tests that are slow or repeated. Baselines (`notes/slice-costs.md`):
- Engine `ci`, `suite` job: 18-41 min.
- Compiler `ci`, the whole test set on Python 3.10 and again on 3.13: 20-36 min each.
- Play `ci`, `rest` part: 13-18 min, on Windows and Linux.

Measure first: per-test or per-step times in each repo. Start with the biggest. No time target; a small saving with full proof beats a large one without.

## Hard limits
- A test is removed or shortened only if another kept test catches the same mistakes. Show it for each: break the code (or data) in a way the old test fails on, and show the named kept test fails too. More than one kind of mistake: one break for each. A group of near-identical tests may share one argument, with the breaks that cover its differences. Coverage percentages or similar names are not proof.
- If you can't show that, keep the test.
- No change to what the product does, to the shared format (`contract/`, schemas), or to working code to make it neater. Test-only hooks only if a test can't be shortened without one, and say so.
- Keep: replay-from-log checks, Windows-against-Linux comparisons, byte-stability checks, the engine's 1,000 random games, the frozen-contract checks, Play's finish line.
- The second Python version is there to catch mistakes that only show on one version. A cut must still catch those.
- Running tests side by side is allowed; every test still runs exactly once per system it ran on, and you show how you checked.
- No git history work.

## Done when
- Each pull request's CI is green and `ci_warnings.py` shows no new warning.
- Each report has: a table `test | time before and after | what still catches it | how shown`; test counts before and after with every difference named; what you looked at and kept, in a line.
- After merge the reviewer records job times and the slice's cost as "after" in `notes/slice-costs.md`; the report gives the times from its own CI run.

## Notes
- Read each repo's `CLAUDE.md` and `HANDOFF.md`; search, don't read test trees whole.
- Play's finish-line jobs run only when a pull request is opened (or by hand); a later push does not rerun them.
- Run only what you changed locally; CI is the full gate.

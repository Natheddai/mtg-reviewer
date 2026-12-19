# Ready-to-paste briefs for Claude Code sessions

Written 2026-12-18 for after the user's reassessment (Duet credit nearly used this week; the user: "Run part 2 here, then
stop for reassessment by me."). Nothing here starts on its own: the user starts each session. Model per START §10 rule 1
(outside Duet): Opus for replacement, layers, copy, pause/resume, decision types or the DSL schema; Sonnet otherwise.
Compiler slices: Sonnet (the user, 2026-12-18: "Yes, from C5").

## Common rules (every builder brief includes them)
Work on a new branch from `origin/main`. Run the repo's tests locally before every push. Open a pull request against `main`,
then stop. Never merge your own pull request. Skills: only `superpowers:systematic-debugging` and
`superpowers:verification-before-completion`. CI is long: do not poll; check once when it finishes. If CI fails on several
pushes in a row, stop and write down what is left in `HANDOFF.md`.

## C5, compiler batch 5 (Sonnet)
```
Repo: natheddai/mtg-compiler (push), natheddai/mtg-reviewer (read only).
Run the connect-and-verify checklist in CLAUDE.md, then read HANDOFF.md.
Slice: C5, compiler batch 5. Ruling: rulings/compiler/COMPILER-2026-12-18-batch5.md in mtg-reviewer (fetch from main; commit it verbatim as your first commit).
Scope: exactly the ruling: re-pin to the engine release it names, compile batch 5's cards and C4's three held-back cards (Torbran, Dragonborn Champion, Opal-Eye) as supported.
Work on a new branch from origin/main. Run bash tools/prepush.sh before every push. Open a pull request against main, then stop. Never merge your own pull request.
Skills: only superpowers:systematic-debugging and superpowers:verification-before-completion.
CI: don't poll; check once when it finishes. If CI fails on several pushes in a row, stop and write down what's left in HANDOFF.md.
```

## E6a, engine batch 6a (Sonnet unless its ruling names a §10.1 area; then Opus)
```
Repo: natheddai/mtg-engine (push), natheddai/mtg-reviewer (read only).
Run the connect-and-verify checklist in CLAUDE.md, then read HANDOFF.md.
Slice: E6a, engine batch 6a. Ruling: rulings/engine/ENGINE-2026-12-18-batch6a.md in mtg-reviewer (fetch from main; commit it verbatim as your first commit).
Scope: exactly the ruling (zone returns and blinks, additional costs, new activated costs and effects, destroying noncreature permanents, scry/draw/discard), plus the cards HANDOFF.md names for E6a.
If the ruling asks for a walkthrough, write it, open the pull request, and stop for the reviewer's go-ahead.
Work on a new branch from origin/main. Run gate 1 and the gate-2 build locally before every push. Open a pull request against main, then stop. Never merge your own pull request.
Skills: only superpowers:systematic-debugging and superpowers:verification-before-completion.
CI: don't poll; check once when it finishes. If CI fails on several pushes in a row, stop and write down what's left in HANDOFF.md.
```

## Reviewer (Opus for engine reviews in a §10.1 area; Sonnet otherwise)
```
Repo: natheddai/mtg-reviewer (push to main); read natheddai/mtg-engine, mtg-compiler, mtg-play.
Read REVIEWER_START.md, then REVIEWER_STATUS.md, then notes/claude-code-briefs.md.
Review the pull request the user names: check CI on its head (every job), read the report, check the ruling's pass bar and the walkthrough go-ahead.
Before every commit run `python3 tools/state_budget.py --file REVIEWER_STATUS.md --archive notes/status-archive.md --ids 'R-[0-9]+' --base origin/main` and write to fit (REVIEWER_START §8).
To approve: merge it as a merge commit guarded by the head SHA, with a title starting "Reviewer approved: <one-line verdict>". Otherwise post the changes needed on the pull request.
One reviewer commit per merged slice: the review file in rulings/<repo>/, the STATUS update, and the next ruling if one is due. Run tools/state_budget.py on REVIEWER_STATUS.md before committing.
Write the next slice's ruling before its builder needs it, but start no builder: the user starts sessions.
If no PR is open, write the next ruling in Next 3.
```

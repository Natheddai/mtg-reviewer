# Engine review — PR 16 (`66f51e1`): combat preview walkthrough update — **go-ahead, with changes**

Date: 2026-12-17 · Reviewer model: Opus · Builder model ruled: Opus · Ruling: `ENGINE-2026-12-17-combat-preview.md` step 1 (and `ENGINE-2026-12-17-credit-rules.md`) · Roadmap: milestone 2; REVIEWER_STATUS "Next 3 slices" item 3.

**In plain terms:** the write-up is sound. The plan from December 5 still holds, the new kinds of questions the engine can ask are each accounted for, and the menace fix is correctly sourced. The builder may start the code. Not merged: the PR merges after the build review, as one slice.

## What was checked
- **Commits** (`4544929..66f51e1`, 5): `5cdaf5a` both rulings, each `cmp`-equal to mtg-reviewer `main`; `c463286` Start doc lines; `bbf7c40` the trim (only `HANDOFF.md` and `docs/archive/handoff-archive.md`; every one of the 203 old non-empty lines is in the new file or the archive, checked line by line; no decisions); `65cbd2f` `tools/state-budget/state_budget.py` byte-equal to `relay/state-budget/`, sums step and budget step in `docs-lint.yml` with `fetch-depth: 0`; `66f51e1` the walkthrough, docs only.
- **State size:** `HANDOFF.md` 6109/10000 bytes, 0 problems against `origin/main` (run by the reviewer).
- **CI on `66f51e1`:** `test`, `dist-check`, `lint` success on push and on pull request; nothing failed. Mergeable, clean.
- **CR checked** (vendored `MagicCompRules_20261106.txt`): 702.111b; 509.1a; 802.4, 802.4a, 802.4b. The menace argument holds: in multiplayer only the attacked player's own creatures block an attacker and other players' blockers are ignored for legality, so one blocker on a menace attacker is always illegal and `CanFixMenace` has nothing left to fix.

## Answers to §10
1. **F4 (`loyal_squire`): fix it in this slice.** One branch of the checker's smoke-deck stocking and a test, as proposed. The report says which verdicts move (fail → pass) and `COMPILER_README.md` says so in the 0.3.41 section, since the compiler's corpus line reads the checker.
2. **Entry-choice defaults: accepted as proposed** (the first option listed, named in `Choices` with its rule and the entering object; `HiddenZoneTouched` when another seat's reveal could not be offered). It matches every other sandbox default; a bot judging combat needs a named, stable answer, not a best one.
3. **`Unexpected` for a never-reached request: accepted.** `Complete = false`, the flag names the request kind, no guess, no exception (I15). Add a test that forces one (a sandbox reaching a request classified *never reached*) so the path is not dead code.

## Changes for the build (each a must)
1. **Menace generality:** `MinimumBlockers(attacker)` is the general "can't be blocked except by N or more creatures" read from the attacker's derived characteristics (menace gives 2), not a menace check under another name; say where a later "three or more" would plug in.
2. **Fuzz digest:** give old and new, the number of games that changed, and show (by a log diff, as batch 3 did) that every changed game differs only at a menace block declaration and what follows from it.
3. **Staging-field test** of §2 runs at every one of the three allowed requests over the four-deck games and the fuzz games, as written; list the fields by name in the test so a new staging field fails it, the same way as the log-reader and request tables.

## Next
Build on the same branch (step 2 of the ruling), then `HANDOFF.md`, the report and `dist/`; push and stop for one build review (Opus).

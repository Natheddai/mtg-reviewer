# Review: Play PR 22, play 0.7.0, the test build (head `93ca41d`)

**Verdict: approved and merged** (`f078d3c`). Date: 2026-12-25. Reviewer: Sonnet, one session, which did not build it. Engine **0.3.70**, decks `8bfadfb` (**279 of 305** deck lines). Code head `97b5114`; `93ca41d` adds only the report and `HANDOFF.md`.

## Done when
- CI at `93ca41d`: build and test on Windows and Linux, the two-system compare and `verify-windows` green.
- Finish line, seeds 11000-11999 at `97b5114`: bot-v1 **940 of 1,000** (94.0%), 1,000 won, 0 replay failures (read from the join job's log).
- `verify` on real Windows: 0 faults.
- **Download for this merge:** [mtg-play-windows](https://github.com/Natheddai/mtg-play/actions/runs/51752484289/artifacts/17836864779), built at `93ca41d` (same tree as the merge), expires 2027-03-25.
- Report gives the cards that don't work by deck (26, built from the deck files), known faults, how to report a bug, and what no machine checked. Not copied to the user's PC.
- The refused "Insufficient mana" click from PR 21: a clicker pressing an unpayable ability; closed.

## Checked
- Engine and deck files byte for byte against `relay/`.
- Every request type in `PLAYER_API.md` has a page prompt and a bot answer (checked by name, not played).
- "Report a bug" saves a game that replays (test run here).

## Found in review, fixed in this PR
- `verify` failed on real Windows: the script pressed "New game" on the end screen. A script fault.
- Three suite failures on the first push (only filtered tests had been run): a missing `SOURCE.txt` sum line; the double-strike test's seed no longer meets its case (now uses 0.6.0's decks as a fixture); no bot role for Cori Mountain Monastery and Winds of Abandon (bot-v1 1.4.1, finish line rerun).

## For the next slice (none holds the merge)
- **The CI suite takes 2 to 2.5 hours** (36 minutes on 0.6.0; Play O-30). It now sets how long every Play merge takes.
- **Late games slow down** (engine O-69): four bot-v1, `--seed 1`, finishes in 160 s here, about 0.1-0.3 s a step past step 2,000. On the known faults list.
- `tests/fixtures/decks-0.6.0/` adds about 17,000 lines for one test.
- Lorehold Archivist's reason on the page is compiler jargon ("layout 'prepare' not implemented").
- After "New game", reloading shows the finished game again (O-27; not on the page's list).

## Not checked by anyone
SmartScreen, unzip by Explorer, a PC without Edge, the look on the user's screen, whether games feel right.

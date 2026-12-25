# Play ruling: the sixteen cards, three fixes, a faster CI and a new build

Date: 2026-12-25 · **Builder model: Sonnet. Reviewer model: Sonnet.** One build session (two at most) and one review session. No walkthrough.
Advances: ROADMAP milestone 3.

**In plain terms:** a new Windows build in which 296 of your 305 deck lines work, the bots use the new cards sensibly, and three faults are fixed. The automatic checks also get much faster. Cost: one large build and one review. What could go wrong: a new card asks a question the page or a bot answers badly, or speeding up the checks takes longer than the rest. Nothing is needed from you until the link arrives.

## Start when
Compiler **C14a and C14b are merged** and the decks of C14b are in `relay/compiler-decks-<sha>/`. **Bugs the user reports from play 0.7.0 come first:** ask the coordinator whether there are any.

## 1. CI under 40 minutes (O-30): do this first
Every check a pull request starts (`ci.yml` and `verify-windows.yml`) finishes within **40 minutes**, from its first job starting to its last job ending, the opened-pull-request finish line included. Waiting for a free runner doesn't count.
**Drop no test or check, and run each as often as now** (the user's words). Same games, same seeds, same turn limits, same two systems, same triggers.
- Today: the suite takes 1h47 to 3h per system, `verify-windows` about 45 minutes, and two of eight finish-line shards about 56 minutes.
- Allowed: split into more parallel jobs, run independent games side by side, make Play's own slow code faster with records unchanged byte for byte.
- When splitting the suite, assign tests so that a new test can't be missed, and show that the list of tests run is the same before and after.
- If a single game is over the limit by itself because of the engine, don't cap or drop it. Report its seed and time as an engine ask.

## 2. Re-pin
`relay/engine-player-0.3.76/` and C14b's decks, byte for byte, sums tested.

## 3. The cards
Do what these notes ask, with their tests: `notes/play-goad.md`, `play-hidden-cards.md`, `play-planeswalkers.md`, `play-classes.md`, `play-ordering-names.md` (part of the last is already in 0.7.0: check, don't rebuild). Where a note and `PLAYER_API.md` of 0.3.76 differ, the API wins.
Also: a token's own text (`PermanentView.Text`) is shown in place of the card's. Every request the pinned engine can ask is answered by each bot and clickable on the page. Bump the agent versions that change.

## 4. Three fixes
- **Reload after New game** (O-27): a reload never shows the finished game again. It shows the start page, or the new game once started.
- **Empty search** (O-21): every search that ends with no card writes "The search found no matching card." to the game log, naming no hidden card. If the engine gives Play no way to tell for some search, say which in the report as an engine ask. Don't guess it from the board.
- **Choices:** go through every question the page can ask. Each says in plain words what the choice does and which card it is about: no internal names, numbers of objects or rule numbers. The report lists each question changed, before and after. Text the engine writes (target and ability text) is not patched: list the bad ones as asks for Duet.

## Done when
- CI green on Windows and Linux within the limit above, replays match, and the report shows the times before and after.
- The finish line completes on 1,000 unused seeds (`HANDOFF.md` names the used ones). A win rate under 70% is reported, not tuned.
- The `verify` skill on real Windows ends with 0 faults, and it clicked at least one of the new kinds of question (say which it never reached).
- The list of cards that don't work and the known faults on the page match this build.
- The report gives the download link of that run's `mtg-play-windows`, the cards that still don't work, the known faults, how to send a bug report (3 lines, plain words) and what no machine checked.
- The build is not copied to the user's PC unless asked.

## Readings for the user
None.

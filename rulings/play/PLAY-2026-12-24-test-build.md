# Play ruling: your test build, near 275 of 305 deck lines

Date: 2026-12-24 · **Builder model: Sonnet. Reviewer model: Sonnet.** One build session and one review session. No walkthrough.
Advances: ROADMAP "Milestone 3 release", step 1.

**In plain terms:** a Windows build of the game with nearly all your deck cards, for you to test before your friends get it. You unzip it and double-click. It shows which cards don't work yet, and its "Report a bug" button saves what we need to find a fault. Cost: one build and one review. What could go wrong: the newest engine asks a question the page or the bots can't answer. Nothing is needed from you until the link arrives.

## Start when
The current Play slice (re-pin to 0.3.67, finish line, auto-pass toggle) is merged, **C12 is merged** and its decks are in `relay/`. C12 should bring the count to about 274 of 305. **Don't wait for C13** or for a later engine slice; don't start if C12 left the count far below 270 (ask the coordinator).

## Build
1. **Re-pin** to the newest `relay/engine-player-<version>/` and newest `relay/compiler-decks-<sha>/`. The engine must be at least the one the decks were built for. Byte for byte, sums tested.
2. **New questions:** every request kind the new engine can ask is answered by the bots and clickable on the page (none shows "unsupported"). Bump the agent versions that changed.
3. **Only if the current slice didn't:**
   - The trigger-order and replacement questions show each item's card name, what the ability does and what set it off, when the pinned engine gives them (Left-over cards 2). Without that engine version, keep what is there.
   - For triggers the page says in plain words that the first one you click resolves last. No rule number in the text.
4. **Already there since play 0.5.0, so check, don't rebuild:** the list of deck cards that don't work yet (made from the deck files) and "Report a bug" (seed, plain-words game log, your answers). Check that the list matches the new decks, and that a report saved from this build replays to the same game.
5. **Known faults:** the page's notes name each still-open fault that hits a deck card (from `REVIEWER_STATUS.md` and the engine reviews since the pin), and drop fixed ones. Include: a very long game with a large board can slow to a crawl (engine O-69, play O-29). Also look at the refused click in `PLAY-2026-12-25-7d5cb80-review.md`.

**Card wording is not this slice.** Wrong or missing target text comes from `Describe.cs`, which is in the engine (Duet's). The page shows what the pinned engine says. Don't patch it in Play.

## Keep in mind
Don't build anything that makes a second human seat harder (ROADMAP "Candidates after milestone 3": online play). No extra work for it now.

## Done when
- CI green on Windows and Linux, replays match, and the finish line completes on 1,000 unused seeds (`HANDOFF.md` names the used ones). A win rate under 70% is reported, not tuned.
- The `verify` skill run on real Windows ends with 0 faults.
- The report gives: the download link for that run's `mtg-play-windows` zip (self-contained: no .NET install), the list of deck cards that don't work, the known faults, how to send a bug report (3 lines, plain words), and what no machine checked.
- The build is not copied to your PC unless you ask.

## Readings for the user
None.

# Play ruling: the release for your friends

Date: 2026-12-31 · **Builder model: Sonnet. Reviewer model: Sonnet.** One build session and one review session. No walkthrough.
Advances: ROADMAP milestone 5, its **last** slice. The second half of the old friends-build ruling.

**In plain terms:** the one version your friends get, with a READ ME and an honest list of what still does not work. You test it before they do. Cost: one build and one review. Nothing is needed from you until the link arrives.

## Start when
Everything else planned for milestone 5 is merged: screen A, the fixes slice, screens B and C, "Resolve all", card art and repeating loops (`ROADMAP.md`). Bugs the user has reported come first: ask the coordinator. Re-pin to the newest `relay/engine-player-*` if it is newer than the pin.

## Build
- `READ ME.txt` is all a friend needs: unzip, double-click, what to do if Windows blocks it, how to quit, and how to send a bug report (press Report a bug, send the file with a few words). It says what the optional card art download does.
- "Known problems", the final list: only faults that are still true for the four decks. Check every line; among those listed on 2026-12-28: the dimmed-spell line goes (no deck card can cause it), the empty-search line says only what is still missing (other players' searches are not logged, O-21), and the Dragon line goes if the pinned engine offers the cast from both lands (if it still skips the Crucible, it names the Crucible only).
- A short hand-check list for the user, naming what no machine has checked (SmartScreen, unzipping in Explorer, a PC without Edge).

## Done when
- CI green on Windows and Linux; games with the four decks end and replay; the `verify` skill on real Windows ends with 0 faults.
- The report gives the `mtg-play-<version>-windows` download link, the known problems and the hand-check list.
- After a re-pin, each agent answers any new request without a refusal; changed agents get a new version.
- The user tests it before any friend gets it. Not copied to the user's PC unless asked.

## Readings for the user
None.

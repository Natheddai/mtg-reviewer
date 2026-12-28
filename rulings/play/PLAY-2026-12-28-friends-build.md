# Play ruling: a build your friends can play, with bug reports that can be replayed

Date: 2026-12-28 · **Builder model: Sonnet. Reviewer model: Sonnet.** One build session and one review session. No walkthrough. Counts as a Play slice for milestone 4's cost comparison.
Advances: ROADMAP milestone 5, its first Play slice.

**In plain terms:** a new Windows zip with the latest game fixes, a truthful "Known problems" list, and a way for us to re-play a friend's bug report exactly. Cost: one build and one review. What could go wrong: a new question reads badly on the page. Nothing is needed from you until the link arrives.

## Start when
1. The engine slice `ENGINE-2026-12-28-restricted-mana-offers.md` is merged and its player folder is in `relay/`; or it stopped without a change, and then pin `relay/engine-player-0.3.84/`.
2. **Bugs or wishes the user has reported since 0.10.0 come first:** ask the coordinator. Faults are fixed in this slice; a large wish gets its own ruling.

## 1. Re-pin
The newest `relay/engine-player-*` named above; decks stay `relay/compiler-decks-af253b9/`. Read the engine review `ENGINE-2026-12-27-ecbfb12-review.md`, "Not blocking, for the Play re-pin".

## 2. What the player sees
- A search that can find nothing: the page says there is nothing to find, and "Take none" asks for confirmation when something could be taken.
- "Known problems" holds only faults that are still true for the four decks. The dimmed-spell line goes (no deck card can cause it). The empty-search line is reworded to what is still missing (other players' searches are not logged, O-21). The Dragon line goes if the pinned engine offers the cast from both lands; if it still skips the Crucible, the line names the Crucible only.

## 3. Replay a bug report
- One documented command takes a bug-report file and replays it with the same seed, decks and answers, then shows or writes the report at that point.
- Done when it reproduces, byte for byte, a report saved from a game that had mulligans, a cancel and a concede; and a report from another version is refused in plain words that name the version to check out.
- The report's contents do not change except as this needs; it still holds no hidden card, name or path (P2).

## 4. Handing it to friends
- `READ ME.txt` is all a friend needs: unzip, double-click, what to do if Windows blocks it, how to quit, and how to send a bug report (press Report a bug, send the file with a few words).
- The report names what no machine has checked (SmartScreen, unzipping in Explorer, a PC without Edge) as a short hand-check list for the user.

## Done when
- CI green on Windows and Linux; games with the four decks end and replay.
- Each agent answers any new request without a refusal; changed agents get a new version.
- The `verify` skill on real Windows ends with 0 faults.
- The report gives the `mtg-play-<version>-windows` download link, the known problems, and the replay command.
- Not copied to the user's PC unless asked. No second human seat is made harder (ROADMAP, online play).

## Readings for the user
None.

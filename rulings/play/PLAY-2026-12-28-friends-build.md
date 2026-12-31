# Play ruling: a build your friends can play, with bug reports that can be replayed

Date: 2026-12-28, amended 2026-12-31 (before building) · **Builder model: Sonnet. Reviewer model: Sonnet.** One build session and one review session. No walkthrough. Counts as a Play slice for milestone 4's cost comparison.
Advances: ROADMAP milestone 5, its second Play slice.

**In plain terms:** a new Windows zip with the latest game fixes, a truthful "Known problems" list, and a way for us to re-play a friend's bug report exactly. Cost: one build and one review. What could go wrong: a new question reads badly on the page. Nothing is needed from you until the link arrives.

## Start when
1. `PLAY-2026-12-31-fixes-before-friends.md` and `ENGINE-2026-12-31-numbers-never-flip.md` are merged.
2. `ENGINE-2026-12-31-player-facing-facts.md` is merged and its player folder is in `relay/`.
3. **Bugs or wishes the user has reported since 0.10.0 come first:** ask the coordinator. Faults are fixed in this slice; a large wish gets its own ruling.

## Sir's findings from 0.10.0 (all fixed in the build friends get)
| Finding | Where it is fixed |
|---|---|
| "Soulcleaver triggered: Soulcleaver dies (watcher)" reads as if it died | engine sentence; **this slice** puts it in the log and on screen |
| No reason when nothing is a legal target (Frodo has shroud) | engine reason; **this slice** shows the ability or card dimmed with that reason |
| Public choices not shown | first Play slice, then **this slice** for choices made on resolution: log, and on screen while the effect lasts |
| Auto-pass stops when only mana can be made | **still open** (PR 32 found no fault and changed nothing): this slice, see below |
| Bots ignore commander damage | first Play slice |

The report answers each of the five with how it was checked.

## From the PR 32 review (2026-12-31)
- **Auto-pass, still open.** No program fault in two probes; the user's cards and moment are not known. Likeliest: a mana source with a second ability that is not mana (Commander's Sphere draws a card, Component Pouch rolls a die), which rightly stops today. A decision card on skipping such abilities is open with the user: apply the answer here. If there is none, ask once, with the cards named. Not looked at: whether a question other than priority can stop an auto-passing player when nothing but mana is possible. Check it.
- `tools/verify`: a "request still running after 30 s" fault names the request.
- Bots always name "Advisor" for as-enters creature types (Herald's Horn, Door of Destinies): name a type the deck has.
- `tools/session-check.sh` on a fresh branch says the state is stale (`docs/design/` changed after `HANDOFF.md`, PR 31): this slice's new `HANDOFF.md` clears it.

## 1. Re-pin
The newest `relay/engine-player-*`; decks stay `relay/compiler-decks-af253b9/`. Read the engine review `ENGINE-2026-12-27-ecbfb12-review.md`, "Not blocking, for the Play re-pin".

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
- Bot and page sums of the engine's numbers cannot overflow at its ceiling (1,000,000,000).
- Each agent answers any new request without a refusal; changed agents get a new version.
- The `verify` skill on real Windows ends with 0 faults.
- The report gives the `mtg-play-<version>-windows` download link, the known problems, and the replay command.
- Not copied to the user's PC unless asked. No second human seat is made harder (ROADMAP, online play).

## Readings for the user
None.

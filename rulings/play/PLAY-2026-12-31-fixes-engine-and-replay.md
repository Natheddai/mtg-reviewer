# Play ruling: newest engine, your findings, search messages and replaying a bug report

Date: 2026-12-31 · **Builder model: Sonnet. Reviewer model: Sonnet.** One build session and one review session. No walkthrough. Counts as a Play slice for milestone 4's cost comparison.
Advances: ROADMAP milestone 5 (the user's playtest findings). The first half of the old friends-build ruling; the second is `PLAY-2026-12-31-friends-release.md`.

**In plain terms:** a Windows build with the newest game engine, your findings fixed, clearer search questions, and a way for us to re-play a bug report exactly. Cost: one build and one review. What could go wrong: a new question reads badly on the page. Nothing is needed from you until the link arrives.

## Start when
1. `PLAY-2026-12-31-screen-a-table.md` is merged.
2. `ENGINE-2026-12-31-player-facing-facts.md` is merged and its player folder is in `relay/`.
3. **Bugs the user has reported since 0.10.0 come first:** ask the coordinator. Faults are fixed in this slice; a large wish gets its own ruling.

## Sir's findings from 0.10.0
| Finding | Where it is fixed |
|---|---|
| "Soulcleaver triggered: Soulcleaver dies (watcher)" reads as if it died | engine sentence; **this slice** puts it in the log and on screen |
| No reason when nothing is a legal target (Frodo has shroud) | engine reason; **this slice** shows the ability or card dimmed with that reason |
| Public choices not shown | first Play slice, then **this slice** for choices made on resolution: log, and on screen while the effect lasts |
| Bots ignore commander damage | first Play slice |

The report answers each of the four with how it was checked.

**Auto-pass is closed, not a fault** (user, 2026-12-31): the stop was Magda's five-Treasure search at an opponent's end step, with both boxes ticked, and it was right. Do not look for a cause or change the behaviour: Commander's Sphere's draw and similar keep stopping. Drop the auto-pass item from `HANDOFF.md`.

## From the PR 32 review
- `tools/verify`: a "request still running after 30 s" fault names the request.
- Bots always name "Advisor" for as-enters creature types (Herald's Horn, Door of Destinies): name a type the deck has.

## 1. Re-pin
The newest `relay/engine-player-*`; decks stay `relay/compiler-decks-af253b9/`. Read the engine review `ENGINE-2026-12-27-ecbfb12-review.md`, "Not blocking, for the Play re-pin".

## 2. Searching
A search that can find nothing: the page says there is nothing to find, and "Take none" asks for confirmation when something could be taken. A "Known problems" line this slice makes false is removed; the full pass over the list is the release slice's.

## 3. Replay a bug report
- One documented command takes a bug-report file and replays it with the same seed, decks and answers, then shows or writes the report at that point.
- Done when it reproduces, byte for byte, a report saved from a game that had mulligans, a cancel and a concede; and a report from another version is refused in plain words that name the version to check out.
- The report's contents do not change except as this needs; it still holds no hidden card, name or path (P2).

## Done when
- CI green on Windows and Linux; games with the four decks end and replay.
- Bot and page sums of the engine's numbers cannot overflow at its ceiling (1,000,000,000).
- Each agent answers any new request without a refusal; changed agents get a new version.
- The `verify` skill on real Windows ends with 0 faults.
- The report gives the `mtg-play-<version>-windows` download link for the user to try, and the replay command.
- Not copied to the user's PC unless asked. No second human seat is made harder (ROADMAP, online play).

## Readings for the user
None.

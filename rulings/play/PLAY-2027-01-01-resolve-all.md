# Play ruling: identical triggers and "Resolve all"

Date: 2027-01-01 · **Builder model: Sonnet. Reviewer model: Sonnet.** One build session and one review session. No walkthrough.
Advances: ROADMAP "Huge numbers" 3.

**In plain terms:** when the same trigger is waiting many times, the screen shows it once with a count and what happens, and you can resolve them all with one click. Cost: one build and one review. What could go wrong: it stops too often or too seldom. Nothing is needed from you until the link arrives.

## Start when
The player folder of `rulings/engine/ENGINE-2027-01-01-stack-preview.md` is in `relay/`, and play speed is merged. Re-pin to it first (`relay/engine-player-0.3.95/` or newer); decks unchanged. The re-pin brings one new question, `LoopAnswerRequest` (PLAYER_API.md 4zh): the page must ask it in plain words, and every bot must answer it as plainly as possible with a new version number (ROADMAP: Normal stays otherwise frozen). Card art must be merged. Ask the coordinator for newer bug reports first.

## Build (mtg-play `docs/SCREEN.md`, "Controls"; picture 2)
1. **Stack list:** a run (the preview's `Run`) is one line, "Name ×N, whose triggers".
2. **Pop-up** when you get priority with a run of 2 or more on top: "Name triggered N times", what each does, the end result from the preview. Where the preview is not complete, say why and show no number it did not give. Buttons: Resolve all N, One at a time, a number + "Resolve this many"; the box "Always resolve all for this card this game"; the line "Stops by itself if someone responds or you have a choice to make." Any player's triggers.
3. **Resolving** only ever passes your priority, one engine pass at a time, and stops at: anything new on the stack that is not part of the run, any other question, the number asked for, the end of the run, or your own "Stop" button. It then says why it stopped. It never answers a choice for you.
4. **Always** skips the pop-up for that card for the rest of this game, with the same stops. It can be turned off from the stack line.
5. **Ordering** (603.3b): your identical triggers are one line in the order question ("N × Name"), moved as a block; it is still asked.

6. **Stack height:** while a card is pointed at, the stack list can be as low as 90px (card art). The run line and its "always" switch stay usable there, at Large text too.

## Done when
- A test of the stops: a response, a new different trigger, a choice, a number; only Pass is ever sent; replay matches.
- A check with 1,000 identical triggers: the pop-up shows at once, "Resolve all" is two clicks at most, and the report gives how long they take with four seats (over a minute is a finding, with where the time goes).
- Screen check passes at 1920x1080, normal and Large; `verify` on real Windows 0 faults; CI green; the report gives the download link.

## Known limits
A run is only what the engine calls the same. Loops are the next huge-numbers slice.

## Readings for the user
None.

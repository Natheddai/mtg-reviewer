# Play ruling: Crown, Leonardo, Strionic Resonator, Wyll's Reversal, and a new build

Date: 2026-12-26 · **Builder model: Sonnet. Reviewer model: Sonnet.** One build session (two at most) and one review session. No walkthrough.
Advances: ROADMAP milestone 3.

**In plain terms:** a new Windows build in which 300 of your 305 deck lines work, with the computer players using the new cards sensibly. Cost: one build and one review. What could go wrong: a new question is answered badly by a bot or reads badly on the page. Nothing is needed from you until the link arrives.

## Start when
0.8.0 (PR 24) is merged **and** compiler C16's decks are in `relay/compiler-decks-<sha>/` (needs engine 0.3.79). **Bugs the user reports from 0.8.0 come first:** ask the coordinator whether there are any.

## 1. Re-pin
`relay/engine-player-0.3.79/` and C16's decks, byte for byte, sums tested.

## 2. The cards
- **Crown of Gondor, Leonardo:** do all of `notes/play-sneak.md` (monarch on the page, the two sneak questions, bot-v1 and sneak, bot-v1 and the crown).
- **Strionic Resonator, Wyll's Reversal** (engine report of 0.3.79, "Play", and `PLAYER_API.md`; `notes/play-stack-copies.md` if it exists):
  - `ChooseCopyTargetsRequest` has `Original` and `Current`: the page says whether it asks for the spell or ability itself or for the copy, shows the present targets, and offers "keep them all" (the empty answer). One target may be changed and the others kept; there may be fewer options than targets.
  - bot-v1 uses Strionic only when the copied ability helps it, and keeps all targets unless a new one is clearly better for it (move harm off its own things). Using Wyll's Reversal badly is worse than holding it.
  - Each bot answers the new questions without a refusal; a test per agent.
- Every other request the pinned engine can ask stays answered and clickable. Bump the agent versions that change. Update "Known problems".

## 3. Left open by 0.8.0 (`PLAY-2026-12-26-7dfda3b-review.md`)
Fix or carry, saying which in the report, these and everything `HANDOFF.md` leaves open:
- A browser that unloads the tab for 3 minutes would stop the program (from the code, never tried): try it.
- "Who is thinking" during a long concede was not checked by eye.
- The log can't say what a search found when there was nothing to take or it was another player's (O-21): an engine ask, carry it.

## Done when
- CI green on Windows and Linux, replays match, the checks within 40 minutes.
- The finish line completes on 1,000 unused seeds. A win rate under 70% is reported, not tuned.
- The `verify` skill on real Windows ends with 0 faults and clicked a sneak and a new-targets question (say which it never reached).
- The report gives the download link of that run's `mtg-play-windows`, the cards that still don't work, the known faults, and what no machine checked.
- The build is not copied to the user's PC unless asked.

## Readings for the user
None.

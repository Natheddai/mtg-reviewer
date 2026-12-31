# Play ruling: fixes before the friends build (the part that needs no new engine)

Date: 2026-12-31 · **Builder model: Sonnet. Reviewer model: Sonnet.** One build session and one review session. No walkthrough. Counts as a Play slice for milestone 4's cost comparison.
Advances: ROADMAP milestone 5.

**In plain terms:** auto-pass stops bothering you, bots respect commander damage, and the log shows more of what was chosen. No zip for friends yet: that is the next Play slice. Cost: one build and one review. Nothing is needed from you.

## Start when
The engine slice `ENGINE-2026-12-28-restricted-mana-offers.md` is merged (pin its player folder) or stopped (pin `relay/engine-player-0.3.84/`). Runs at the same time as `ENGINE-2026-12-31-numbers-never-flip.md`. Ask the coordinator for newer bug reports first.

## 1. Auto-pass
"With auto-pass on, never stop me when all I could do is make mana" (Sir).
**Reproduce it first; the cause is not known.** Things to check: auto-pass stays off after a refused answer; mana the engine offers without marking it a mana ability; an action offered as payable that only restricted mana could pay (the re-pin should fix that). Fix what is Play's. An engine offer that cannot be completed goes in the report with seed and card.

## 2. Bots and commander damage (903.10a: 21 from the same commander)
The view already gives the damage per commander; the bot does not read it.
- Blocking: the nearer a commander's total is to 21, the more the bot gives up to stop it, and it chump-blocks rather than reach 21.
- Removal: that commander ranks higher as its total nears 21.
- The same for its own attacks: prefer the opponent its commander can finish.
- New bot version; `docs/BOT_V1.md` says the rule. Test with two commanders whose damage must not be added together.
- Report the 1,000-game win rate; it must stay at 70% or more.

## 3. Choices in the log, from what the view already shows
- Modes and X of every player's spells and abilities, and as-enters choices, get a log line.
- On screen: they show on the stack item or permanent for as long as it is there.
- What the view does not show (choices made on resolution) waits for `ENGINE-2026-12-31-player-facing-facts.md`; the report lists what was tried and missing.

## Done when
CI green on Windows and Linux; games with the four decks end and replay; `verify` on real Windows with 0 faults; report in `reports/`.

## Readings for the user
None.

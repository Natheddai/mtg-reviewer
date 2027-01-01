# PLAY 2027-01-01: play speed

2027-01-01. Builder: Sonnet. Reviewer: Sonnet. No walkthrough.

**Advances:** Sir's play test: watch what the bots do.

**In plain terms:** you can slow the bots down and see each of their moves as it happens.

## Sir's words (they are the goal and the limits)
> Add an adjustable play speed, so I can watch the bots make their moves.
> Goal: at a slow speed I can follow every bot move without reading the log.
> - Speeds: Instant (as now), Fast, Normal, Slow, and Step, where I press Next for each move. Plus a Pause button. I can
>   change it mid-game, and the game remembers my choice.
> - Each move a bot makes (land, spell, ability, attack, block, trigger resolving) is shown as it happens: who did it,
>   the card large enough to read, and its targets highlighted.
> - Bot passes with nothing happening take no time. Identical triggers or tokens count as one move.
> - "Skip until my turn" goes at full speed.
> Done when: at Slow I can name every spell and attack from a full round of three bots without opening the log, and
> Instant is as quick as today.
> Limits: speed changes only what I see, never the game. The same seed and choices give the same game at every speed,
> and a bot's hidden cards stay hidden. Headless and Deck Lab games are never slowed.

## Start when
The card picker and creature type picker slices are merged. Branch from `origin/main`.

## Build
1. The runner keeps playing as now; the server keeps, for each bot move, what the human seat may see (P2) and the page
   plays them in order. Pacing never blocks or reorders a decision, and nothing about speed goes into a record (P3, P6).
2. What a move is comes only from the human seat's view and events. A fact the engine does not give (for example a
   resolving trigger's targets) is left out and reported as an engine ask, never guessed.
3. Name the three delays in one place. Step waits for Next; Pause holds at any speed. Instant queues nothing.
4. In `tools/verify/browser.mjs`, the "moves away from the pointer" fault also prints the covering card and both boxes.
5. The choice is kept where "Large text" is kept. Answer buttons are off while moves are still being shown.

## Carried from the PR 37 review
Paying for a commander or an exiled card still says "for it" and shows no printed cost. Fix it: name the card and its price.

## Carried from the PR 38 review
- Cultivate's second question (which land goes where) is still name buttons: show the cards, as the picker does.
- A search shows every basic land copy as its own card: show one card per name.

## Done when
A test that one seed and one set of answers give a byte-identical record at every speed; tests that passes add no move,
identical triggers or tokens add one, and no hidden card appears in a queued move; `tools/verify/screen.mjs` passes
with a move shown; the Windows verify passes; a report, `HANDOFF.md` and a Windows build for Sir.

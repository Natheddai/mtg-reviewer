# Engine ruling: identical tokens as one group (huge numbers 2)

Date: 2026-12-31 · **Built, reviewed and merged by Duet. Builder model: Opus. Reviewer model: Opus.** Written walkthrough first, then wait for go-ahead.
Advances: ROADMAP "Huge numbers", slice 2. **Starts after `ENGINE-2026-12-31-player-facing-facts.md` has merged** (one engine slice at a time). It does not wait for the screen slices (user, 2026-12-31).

**In plain terms:** a board with a thousand copies of one token plays without noticeable waiting. Cost: a walkthrough, a build and a review. What could go wrong: a token that should behave differently is treated like the rest. Nothing is needed from you.

## Goal (user)
Identical tokens are handled as one group inside the engine. **1,000 tokens with no noticeable waiting.** No token limit.

## Done when
- A token that differs in anything the rules can see (tapped, counters, damage, attachments, controller, when it arrived, effects on it, attacking, blocking) leaves the group. Each token stays its own object to the rules (CR 111).
- Games play out the same with and without grouping: the same legal actions and results, and replays match.
- Measured before and after, at 1,000 and 10,000 tokens: creating them, offering actions, declaring the attack, combat, a board-wide effect, and building a player's view. The report gives the times and where it stops being usable.
- `PlayerApi` changes only by adding. A player folder in `relay/`.

## Hard limits
Checklist: `notes/engine-slice-checklist.md`. No new cards, no per-card code. Counts stop at the ceiling of `ENGINE-2026-12-31-numbers-never-flip.md`.

## Readings for the user
None.

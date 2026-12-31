# Engine ruling: identical tokens as one group (huge numbers 2)

Date: 2026-12-31 · **Built, reviewed and merged by Duet. Builder model: Opus. Reviewer model: Opus.** Walkthrough: `ENGINE-2026-12-31-identical-tokens-walkthrough.md`. Walkthrough approved with changes (`ENGINE-2026-12-31-b73c36d-review.md`). **The builder starts once `ENGINE-2026-12-31-player-facing-facts.md` has merged**, and first does walkthrough §7's recheck.
Advances: ROADMAP "Huge numbers", slice 2.

**In plain terms:** a board with a thousand copies of one token plays without noticeable waiting, and three thousand stays playable. Every token is still its own token: you can tap, target or sacrifice any one of them, and games play out exactly as before. The engine only stops working out the same answer a thousand times. Cost: one build and one review. What could go wrong: a token that has become different is still treated like the rest; the tests below look for exactly that. What stays slow: a thousand tokens that each pump all the others (3 to 5 s a pass in the trial). Nothing is needed from you.

## Goal (user)
1,000 identical tokens with no noticeable waiting on any pass, attack or turn; 3,000 still playable. No token limit. Results identical to handling each token separately. A token that differs (tapped, counters, attached, damaged, just arrived, targeted) leaves the group.

## In numbers (engine only, four players, on the builder's machine, which the report names)
| Board | Any one pass, view, attack or combat step | A round of turns, one attack with everything, a view for each decision |
|---|---|---|
| 1,000 | at most 0.1 s | at most 2 s |
| 3,000 | at most 0.5 s | at most 6 s |

- Each for six boards: plain creatures; the same after one "creatures you control get +1/+1 until end of turn"; creatures with a "+1/+1 to your others" permanent; tokens whose own constant ability changes only themselves (a Construct); Treasures; a mix (a third with counters, some tapped).
- 1,000 attackers against 1,000 blockers, all blocking: at most 1 s a step. One "deals 1 damage to each creature" on 3,000: at most 2 s.
- Measured and reported, no target: 10,000 and 100,000 plain tokens; 3,000 against 3,000, all blocking; 1,000 and 3,000 that each trigger on attacking; 1,000 that each pump the others. The report says where it stops being usable.
- Starting point on 0.3.86 (numbers builder, two players, Release with debug checks; four players: walkthrough §1). There is no limit on tokens made at once; a billion runs out of memory.

| Tokens | Make them | One pass | A round | An attack |
|---:|---|---|---|---|
| 100 | 0.06 s | 0.007 s | 0.3 s | 0.08 s |
| 1,000 | 0.1 s | 0.1 s | 7.3 s | 2.4 s |
| 10,000 | 14 to 16 s | about 14 s | not measured | not measured |

- CI checks work, not seconds: a test counts how many times layer answers are worked out in one pass with 1,000 and with 3,000 tokens, and the two are the same; permanents looked at in that pass grow no faster than the tokens (the main cause today is a search inside each answer).

## Done when
- **Same games:** seeds 0 to 999 give byte-for-byte the same logs with groups on, with groups off, and on the engine version before this slice (`fuzz-digest`); every replay matches.
- **Same answers:** in a test run with groups checked, each member's own answers equal its group's in every state (walkthrough §6).
- One test for each row of the walkthrough's table of what splits a group (§3), and each ablation there fails by name.
- The table above, before and after.
- Ordinary games (seeds 0 to 25) are no slower and allocate at most 0.5% more.
- The combat preview finishes at 10,000 plain attackers: its event budget must not work as a token limit. Its limit of 2,000 decisions stays (walkthrough §5).
- No event, state, log or `PlayerApi` type changes. A player folder in `relay/`.

## R-13 comes with this slice
It is the next slice that touches attacking. Make it the **last commit**, after the "same games" proof, because it changes a result on purpose. Rule and both tests: `archive/ENGINE-2026-12-26-d9b886c-review.md` (engine O-84).

## Hard limits
- Checklist: `notes/engine-slice-checklist.md`. No new cards, no per-card code, no schema change.
- Nothing is multiplied by the size of a group. Sums go token by token through the numbers slice's one module, so its ceiling gives the same result.
- One build session. Out of room: cut in the order of walkthrough §8, never the proof. A cut that misses a target above leaves the goal open: the report names it and the reviewer writes the next slice for it.

## For the Builder project
- **Play, screen B:** needs nothing new from the engine. What the page can rely on: walkthrough §5.
- **Play, bots:** one combat preview costs about 0.1 s with 1,000 attackers, and bot-v1 may ask 128 for one decision. Trying attacks by pile instead of by creature is Play's work.
- **Play, blocks:** the block question lists every attacker for every blocker: 17 MB as JSON for 1,000 against 1,000, 157 MB for 3,000 against 3,000. The page should get one list per pile.

## Readings for the user
None.

# Engine review: identical tokens as one group (0.3.88, PR 69)

Verdict: approve. Head `3af63e4` (code `3ac9ceb`), merged as `fa632ac`. Ruling: `ENGINE-2026-12-31-identical-tokens.md`, with its walkthrough. **Every target is met; the goal is closed.**

## Checked
- CI green on the head (suite, surface, four game shards, dist-check, lint); no new warnings.
- The whole `src` diff and the new tests, read. The key is the whole object record, so a fact added to a token later splits groups by itself. Each event that carries the index touches one or two permanents; every other event that changes a permanent, combat or an effect's set drops it.
- **Can two different tokens share a group?** Checked mode on seeds and crowds the builder hadn't run (63 games, 60 to 150 tokens): one alarm, a mistake of the check itself (finding 1). With it corrected, none.
- **Can the checks fail?** I left out, one at a time, the counters, the turn a token arrived, the effects that hold it, its damage and one carried event, and emptied one list. Each made a test or a random game fail by name.
- **Same games:** 30 crowd games (seeds 100 to 129, 80 tokens) and the ordinary seeds 0 to 25: same log bytes on 0.3.87, on this version, and with groups from two tokens on.
- **Supported cards:** the compiler's newest set, 4,528 cards (4,849 results): the same on 0.3.87 and 0.3.88. The same 5 fail on both, all in the checker's own small scenario, as before.
- R-13: both tests of its ruling, and the ablation. The eight text fixes: all in.
- `dist/` player and checker folders: every SHA256 matches.

## Times on my machine (4 cores, four players, a view for each decision)
| Board | 1,000: a round (slowest step) | 3,000: a round (slowest step) |
|---|---|---|
| Plain | 0.52 s (0.04) | 0.72 s (0.05) |
| After a team +1/+1 | 0.48 s (0.04) | 0.68 s (0.06) |
| With "+1/+1 to your others" | 0.45 s (0.04) | 0.64 s (0.04) |
| Own constant ability on itself | 0.54 s (0.05) | 0.94 s (0.07) |
| Treasures | 0.61 s (0.05) | 1.34 s (0.07) |
| Mix | 0.24 s (0.04) | 0.69 s (0.05) |

1,000 attackers all blocked by 1,000: slowest step 0.74 s. 1 damage to each of 3,000: 0.8 s. Ordinary games, seeds 0 to 25, two runs each, in turn: 24.9 and 24.9 s before, 25.0 and 24.5 s now.

**Still slow, outside the targets:** 1,000 tokens that each trigger on attacking, 14 s for the whole attack (each trigger resolves by itself, no step over 0.03 s; "Resolve all" in huge numbers 3 is about that). Tokens that each pump all the others: 300 take 8 s a round. Not run again: 3,000 blockers against 3,000 attackers, 3,000 attack triggers.

## Findings, none blocks
Both go in the first commit of the next slice (`ENGINE-2026-12-31-screen-facts.md`).
1. The checked mode asks each token whether it may block the attackers, its own group included, so untapped attackers (vigilance) seem to differ. The engine never asks that.
2. The key leaves out whether an attacker was blocked, though the walkthrough lists it. It can only matter once the blocker's owner has left the game, and no shared answer reads it.

## O-87: cause found
Three causes, not one, and three "draw two instead" cards empty a library the same way. Trial fix of about 20 lines, with runs: `ENGINE-2026-12-31-instead-chains.md`. It rides with the next slice.

## For Play
`relay/engine-player-0.3.88/`. No new request or field. A declaration may be refused that was accepted before (R-13): send `Suggested` then. Target prompts read "Choose the target. ..." when the line already names the card. No contract or checker folder: the shapes are those of 0.3.86, only the version number differs.

## Magic scenarios to check
The report's three behave as written: one Soldier of a thousand with a counter or an Equipment is the only one that is bigger; a token made after "creatures you control get +1/+1 until end of turn" doesn't get it; paying to attack a player with one creature doesn't let another stay home while The Eternal Wanderer can be attacked for free.

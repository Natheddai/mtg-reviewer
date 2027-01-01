# Engine review: one effect on any permanent a card can describe (0.3.91, PR 72)

Verdict: approve. Head `8293f6c` (code `4407496`), merged as `9298202`. Ruling: `ENGINE-2027-01-01-one-effect-any-permanent.md`. New: O-90 (the limits of D127).

## Checked
- CI on the pull request is green (suite, surface, four game shards, `test`, dist-check, lint); no new warnings. One red `lint` stands on the same commit, from the branch push: it compares with the branch's own earlier push, where a heading of the hand-off archive had another name. Against `main` nothing is lost.
- The whole `src` diff and the new tests, read.
- **Offers against the printed text.** My own probe: each of the 347 cards on 16 random boards of about 20 real permanents for three players, with tokens, some tapped, attackers and blockers declared. What may be chosen was worked out from the card's English text, by code that shares nothing with the engine. 3,758 offers, 19,465 permanents offered and 40,965 not: **the engine offers what its card data says every time**, hexproof, shroud, protection, "another" and "you control" included. 289 of the 298 cards with a target were offered one; the others need a condition or an event my board didn't make.
- **Read again as it resolves.** One thing changed between choosing and resolving (tapped, +3/+3, -2/-0, flying gained or lost, shroud, out of combat): 488 targets no longer fitted and nothing was done to any of them; in the 2,392 others the effect happened, or there was nothing to do (already tapped, indestructible). Nothing else was touched.
- **New targets** (Deflecting Swat, 850 times): the same list as at the cast, and a permanent outside it is refused.
- **No card lost:** the compiler's 5,529 supported cards (5,906 entries) through the published checkers of 0.3.90 and 0.3.91, as v0.49 and as v0.50: none that passed fails, 31 more pass. "Up to one" isn't in the table and goes on through the older shapes.
- **The four tests changed after the full run** name the new version and two new readers of the log. None was loosened.
- **Ablations of my own:** "nonblack" ignored fails five tests by name, a wrong source kept in the payment plan fails one. A third (an ability on its own permanent doesn't ask whether it is still there) fails none, because each effect asks again itself.
- `dist/`: every SHA256 matches.

## Found
**Three of the 346 cards are read wrong by the compiler, not by the engine.** "Destroy target artifact, enchantment, or creature **with flying**" (Broken Wings, Return to the Earth) and "... or creature **with power 4 or greater**" (Make Your Move): the compiler's data asks for flying, or power, of all three, so an ordinary artifact can't be chosen. `check-card` can't see it: it plays the data. So 343 cards can come in at the next re-pin, and these three once they are mended.

**For the compiler's next re-pin** (none of these is supported today):
- Broken Wings, Return to the Earth: `"anyOf": [{"of":"permanent","types":["Artifact"]}, {"of":"permanent","types":["Enchantment"]}, {"of":"permanent","types":["Creature"],"anyKeywords":["flying"]}]`. Tried: both pass and offer the right things.
- Make Your Move: leave out. The engine doesn't take power inside a member yet (finding 2).
- The same misreading waits in Airship Crash and Shower of Arrows, which need more besides. "Creature or planeswalker with mana value 3 or less" is right: a mana value goes with both.
- The text check should catch it: a "with ..." after the last of several kinds belongs to that kind alone when the others can't have it.

## Findings, none blocks
1. `described-broken-wings.json`, a file the contract offers to copy from, has the misreading too. First commit of the next slice.
2. `stats` inside a member of a described target (Make Your Move): with the rest of group 3.
3. "-4/+0" is shown where the card says "-4/-0". First commit of the next slice.
4. Three version lines carry their whole history as a comment (`Dsl.cs` 12 KB and 5 KB, `PlayerApi.cs` 7 KB), and every diff prints each twice. First commit: cut them to one line; the history is in the changelog and the reports.

## Found beside it: most of an answer's time goes to a check that has nothing to do
For the play-ahead plan I measured where an answer's time goes: four decks at turn 24, 50 random answers from there. 222 to 365 µs each, **about 80% of it in state-based actions** (704.3), looked through again after every pass though nothing but the pass had happened; the offers take 10 to 70 µs, writing the events 1 to 5. Tried: skip the check when only priority has passed since it last found nothing. **86 to 110 µs an answer, the same results in 160 of 160 tries.** Ten lines: `notes/sba-kept-trial.diff.txt`. Every game between bots gets faster by it, so it goes first in the next slice.

## The next slice
`ENGINE-2027-01-01-play-ahead.md`, with its walkthrough in `ENGINE-2027-01-01-play-ahead-walkthrough.md`. Speed is a slice of its own only if the target is missed.

## Cost
Build $26.20 (its session's own estimate), this review about $15 (an estimate): about $41, far above $25. What drove the build, as far as its record shows: its last part alone took 25 steps and each read about 345,000 tokens again, past the 300,000 ceiling of START §7. It ran the 1,000 games more than once and came back for four tests that only name the version. The review's extra is the probe and the play-ahead plan. For the next one: push and hand over at 150,000; change the lists that name the version, the schema and the log's readers before the full run.

## Magic scenarios to check
The report's three behave as written. Besides: you aim Plummet at a flyer and in response it loses flying: nothing happens. You aim Assassinate and change its target with Deflecting Swat: only another tapped creature can be chosen.

The probe, for the next card group: `notes/probes-described-targets/`.

# Review: Play PR 21, play 0.6.0 (head `7d5cb80`)

**Verdict: approved and merged** (`cb52f4f`). Date: 2026-12-25. Reviewer: Sonnet, one session, which did not build it. Engine **0.3.69**, decks `72270b2`, both byte for byte. Code head `a4196b4`; `7d5cb80` adds only the report and `HANDOFF.md`.

## Checked
- CI on `a4196b4` and `7d5cb80`: build and test on Windows and Linux, the two-system compare and `verify` (0 faults) green. The finish line is skipped on those pushes by design.
- "Only stop when something is happening": the four stops Sir named are in the code and tested, with the free Flawless Maneuver case. It starts off, is remembered, and only ever picks Pass. Ablation (the blocks-declared stop removed): the combat test failed, as it should. Real Windows, same game (frodo seed 0): **239 priority stops off, 149 on**, Dain won on turn 93 both times.
- Trigger order: "The first one you click resolves last" checked against the engine's placement order in three games. Rule numbers are stripped. Card name, ability text and cause now show too (engine 0.3.69 gives them).
- Agents cancel an attack cost that would take their last life.

## Finish line: met
Seeds 9000-9999, bot-v1 1.4.0 against three random-2: **919 wins in 999 finished games (92.0%); 919 of 1,000 counting the unfinished one as a loss**. Dain 244/250, frodo 238/249, slow_samurai 221/250, vrondiss 216/250.
- Seven of eight shards are CI (806 of 875, read from the job logs). Even with all of shard 6 lost that is 80.6%, so the bar stands on CI alone.
- Shard 6 without seed 9757 (113 of 124) was run in the builder's container, and `finish-line` (the join) did not run. Accepted, not re-run.
- Run on engine 0.3.67; 100 games on 2000-2099 match on 0.3.69 (builder's check, a sample).
- The earlier run on 8000-8999 (bot-v1 1.3.0) was 937/1,000; it was run again because the bot's profile changed.

## Found in review, fixed in this PR
- A library look with a least number and two destinations (Green Sun's Twilight) stuck the game on the page.
- It pinned engine 0.3.68, which was withdrawn; now 0.3.69.

## Slow games (engine O-69)
Seed 9757 does not finish (over 2 hours in CI; near 380 MB, still taking decisions; play O-29). Seeds 7349 and 7433 also ran past an hour on 0.3.66, with no memory fault. So O-28, the memory crash, is closed; the slowness is not.
- **Reproduce:** `dotnet run --project src/MtgPlay.Cli -c Release -- run --games 1 --seed 9757 --agents bot-v1,random-2,random-2,random-2 --rotate-agents --max-turns-per-seat 60` at mtg-play `a4196b4` (not tried by this reviewer).
- **Could Sir hit it?** Possibly, rarely. These are bot games, and the app's computer players are random-2. But the sampled stacks include the engine's own pricing and target listing, which the app calls too, so a very large board in a long game could crawl. Not measured in the app.
- It does not hold the merge. The test build lists it under known faults (`PLAY-2026-12-24-test-build.md` §5).

## Not checked by anyone
Mana in any combination and the pay-as-it-resolves wording in a played game; modes, gift, X, free cast and plays from exile by clicking; SmartScreen, unzip by Explorer, a PC without Edge. One refused click ("Insufficient mana") in a passing `verify` game was not looked into: carry to the test build.

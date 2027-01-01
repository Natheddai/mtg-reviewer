# Engine review: an imagined game is copied at any question (0.3.93, PR 74)

Verdict: approve. Head `7a6aec3` (code `267326f`), merged as `efb8a26`. Ruling: `ENGINE-2027-01-01-play-ahead-copies.md`, its sections 1 and 2; sections 3 and 4 go to `ENGINE-2027-01-01-play-ahead-threads.md`. New: D129, I26 extended, `PlayerApi` 1.42.0. No schema change.

## Checked
- CI on the pull request is green on the pushed head: suite, surface, the 1,000 games in four shards with their floors, `test`, dist-check, lint; no new warnings.
- The whole `src` diff, the field table, the new tests and the report, read. The report is complete: the build session was closed right after it, and nothing is missing.
- **What two copies share, by a way of my own** (`notes/probes-play-ahead/Probe74.cs.txt`, A). The builder's walk reads the types that fields are declared with; I followed the objects themselves from a game and its copy, at 413 copies and 32 kinds of question, and listed all that both hold and that could change in place. Two things: the card database (made once; its switches are worked out before the game begins) and the effect list of an ability that is running (`AbilityRun.Effects`), which nothing writes to after it is made. No engine, no function, no list of the real game. Each of the builder's planted faults for the waiting replacement, the batch of state-based actions and the trigger group shows up in this list at once.
- **Copies played in turns** (B): 89 trees of copies, copies of copies too, 1,055 ends, one answer here and the next there, 8,446 refused answers between, split 373 times in the middle of a cast or another step. Each end against a game imagined afresh and never copied: **the same state, log, question and views in all 1,055**, shuffles and dice included, and the real game stayed as it was. (A shared log is caught at every end. A shared replacement or trigger group is not met by these games; probe A and the builder's test catch both.)
- **Hidden cards:** last review's name search, now on a copy: 2,366 positions, no hidden card's name or id. What it still lists are words of the rules that a card is also called by: creature types of public cards, and the names of the kinds of answer. By the field table too, a copy holds nothing that the imagined game doesn't.
- **The real game isn't touched:** 15 games with and without 1,364 copied games played between the moves: the same logs.
- **The same again:** 39 positions, 400 answers each, twice: equal.
- **The same games as 0.3.92:** seeds 0 to 79, old and new side by side: the same digests (the builder did all 1,000). **No slowdown:** the four game jobs on GitHub took 1:57 to 3:09 minutes, for 0.3.92 2:29 to 3:20.
- **No supported card lost:** of the engine's code only the imagined game and how a commander's name is looked up changed (the same answer: the lowest id); no file of the card language, the loader or the checker but the version number. The four decks (305 entries) through both published checkers: all pass, the same results.
- **Speed**, without debug checks, one core: a copy 0.002 ms; `Imagine` 0.45 ms (the builder has 0.25, after more warming up; the aim was 0.5); an answer 0.088 ms with the random player's work in it. The claims hold.
- `dist/`: every SHA256 matches.

## The builder's three questions
1. Each "shared" in the table is right (probe A). 2. `TryReal` marks a real engine as an imagined one in the tests only; `CopyImagined` refuses any other and nothing public reaches it. 3. Yes: the refusal reads the guess's `Definitions` only, and gives no hint of what the real game holds.

## Findings, none blocks (first commit of part three)
1. The type walk misses a list behind an interface, and doesn't look at what the cloned fields hold. Nothing is wrong today; probe A belongs in the suite.
2. For several threads: `CardDatabase._triggerRefs` is filled when first asked and isn't among the switches worked out beforehand. Built whole before it is set, so harmless, but it belongs in that slice's table.

## For the compiler lane
Nothing new: 0.3.93 reads and checks cards as 0.3.92 does. A re-pin can take either.

## For Play
`PLAYER_API.md` §4zi: `ImaginedGame.Copy()`. Imagine once for a guess, copy for every line tried, all on one thread for now. A guess that names a card the engine doesn't support is now refused by name: leave that card blank. No new request kind.

## The next slices
`ENGINE-2027-01-01-play-ahead-threads.md` (short, with a stopping point), then `…-stack-preview.md`. Group 3's ruling is for the reviewer of the threads slice, from a fresh run of `tools/bucket_rank.py` after the compiler's next merge.

## Cost
Build about $8 (the coordinator's guess: the session was closed before it reported a figure), this review about $7 (an estimate): about $15. The build stopped at the ruling's stopping point. Part one cost about $20.50, not the $35 its review says (build $13.27, review $7.23).

## Magic scenarios to check
- You are casting Lightning Bolt and are asked for the target. The bot copies the game there and tries the creature in one copy and the player in the other: each goes its own way.
- Two copies both shuffle and draw: they draw the same card. For other luck the bot imagines again.
- In one copy the bot's commander dies and goes to the command zone. In the other, and in your real game, it is still on the battlefield.

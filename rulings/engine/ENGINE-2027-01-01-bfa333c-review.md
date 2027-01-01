# Engine review: a bot can play ahead on guessed cards, part one (0.3.92, PR 73)

Verdict: approve. Head `bfa333c` (code `ceeaff1`), merged as `a8ceb86`. Ruling: `ENGINE-2027-01-01-play-ahead.md`, parts 1 and 2 of its walkthrough's §8. New: I26, D128, O-91, `PlayerApi` 1.41.0. No schema change.

## Checked
- CI on the pull request is green on the pushed head, so after the builder's last fix too: suite, surface, the 1,000 games in four shards with their floors, `test`, dist-check, lint; no new warnings.
- The whole `src` diff, the leak test, the truth test and the tables, read.
- **Hidden information, by a way of my own.** The builder's test compares two games that differ only in hidden cards. It can't see a hidden name that a record of the state holds, because both games hold the same record. So I kept, for each seat, every card name it could have known at any time of the game, imagined with nothing guessed, and searched all that came out and all that lies inside for the other names: database, state, log, and 25 answers' questions and views. 2,366 positions of 32 games, four with commanders and 14 with the newest cards: **no hidden name and no hidden card's real id anywhere.** (`notes/probes-play-ahead/`)
- **Leaks I planted:** the hidden cards' definitions in the imagined database; new ids that follow the real ones' order; a commander in an opponent's hand still marked. The builder's leak test fails on each.
- **The real game isn't touched:** 15 games played with and without 1,364 imagined games of 40 answers between the moves: the same logs to the last byte, chance included.
- **The same answers give the same imagined game:** 39 positions, 400 answers each, twice in a process and in three processes.
- **The 13 changed games:** the 15 seeds of that group (62, 126, ... 958) with the corrected Broken Wings card and the corrected "-4/-0" taken back: each log is 0.3.91's again. Seeds 0 to 125, old and new side by side: the same but for seed 62, which is one of them.
- **No supported card lost:** the compiler's 5,485 supported cards (5,861 entries) through the published checkers of 0.3.91 and 0.3.92: the same answer and sentence for every one.
- **No slowdown:** the four game jobs on GitHub took 2:29 to 3:20 minutes, for 0.3.91 3:04 to 4:02.
- **Infernal Scarring**, the whole card: destroyed by a single spell, sacrificed as a cost, lethal damage, together with another: one card each for the creature's controller. Exiled or returned to hand: none. The repair reads the state just before the move, as 603.10a has it, and also holds for a creature that had lost its abilities.
- The skipped check of state-based actions reads the state and nothing else, `CheckStory` and the commander offers included, and the comparison is by reference, so it can only check too often, never too seldom.
- `dist/`: every SHA256 matches.

## The builder's four questions
1. Each "keep" in the log table is public, or an id that nothing shows: no list or sentence reads it out. 2. The public records name only cards the seat has seen (the search above). 3. Nothing but the state. 4. Right: read before it leaves.

## Findings, none blocks (all in part two's first commit)
1. A guess may name a card the engine doesn't support: it is offered, then casting it is refused with the reason. Better to refuse the guess.
2. The name search above belongs in the suite.
3. `Imagine` takes 1.7 ms here. Not for the definitions, as the report supposes (0.15 ms): making the objects anew takes 1.1 ms, finding commanders and face-down cards 0.5 ms.

## For the compiler lane
**Infernal Scarring can come back** at a re-pin to 0.3.92: both folders are in `relay/`, as `COMPILER-2027-01-01-engine-0.3.91.md` asks for, and the compiler's O-40 with its refusal can go. Broken Wings in `contract/COMPILER_README.md` is corrected too. Nothing else changed for the compiler.

## For Play
`PLAYER_API.md` §4zi. New beside `Imagine`: `CardView.Owner` for a card face down in exile. Waiting for copies (part two) before building on it is wise; no new request kind.

## The next slices
`ENGINE-2027-01-01-play-ahead-copies.md` (part two: copies, several at once, the measurement, and where to stop), then `…-stack-preview.md`. Group 3's ruling is for the reviewer of part two.

## Cost
Build about $25 (an estimate from token counts; its session restarted midway and its own counter shows only $13.27), this review about $10 (an estimate): about $35, above $25. Driver: the build's context grew to about 636,000 tokens, more than four times the 150,000 at which START §7 and the walkthrough's §8 tell a builder to hand over, and each step read it again. Part two's ruling names the stopping point.

## Magic scenarios to check
- You hold Divination, and an opponent's commander was shuffled into their library. The bot plays ahead: it meets the commander only where its guess puts it.
- Your creature with Infernal Scarring is hit by a single Murder: you draw. It is exiled instead: you don't.
- Broken Wings can destroy an ordinary artifact, and a creature only if it flies.

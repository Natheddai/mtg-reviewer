# Engine review: copies of an imagined game on several threads, and what a try costs (0.3.94, PR 75)

Verdict: approve. Head `967f0ee` (code `7309f2b`; after it only documents and `dist/`), merged as `845601d`. Ruling: `ENGINE-2027-01-01-play-ahead-threads.md`, all of it. New: D130, `PlayerApi` 1.43.0, the command `play-ahead-cost`. No schema change. **Play-ahead is complete.**

**In plain terms:** a bot can now try several lines at once, and trying them at once changes nothing about how they end. It gets about 930 tries a second, just short of the 1,000 we wanted. The cause is found and the repair tried: about three times as fast. It opens the next slice. Nothing is needed from you.

## Checked
- CI is green on the pushed head: suite, surface, the 1,000 games in four shards with their floors, `test`, dist-check, lint; no new warnings. Two older commits of the branch fail the documents lint only (the hand-off was two bytes too long); the head passes.
- The whole diff. In the engine only two version numbers and a comment changed, so everything the last review found about hidden cards, the real game and its random numbers still holds: the code is the same.
- **The two tables** (`ChangingStatics`, `ChangingObjects`), each reason held against the code. The tables per state are filled under a lock, or with one reference to something made whole; `_triggerRefs`, `_activatedTargets` and the four of `TokenGroups` are references, so none is ever seen half made. By a search of my own over the 293 static lists, tables and arrays: the engine adds to none of them while games are played (`EffectHooks.RegisterContinuous` and its two neighbours are called by nobody).
- **Three clashes tried** (`notes/probes-play-ahead/Probe75.cs.txt`):
  - C: games handed from thread to thread, copies of copies three deep, no pauses, 4 and 13 threads on 4 cores: 7,056 ends, all as on one thread.
  - D: the real game goes on, with its views and new guesses, while three threads play 2,601 tries copied from it: 12 real games, the same logs as alone, and every try as on one thread. So a bot may think while the game goes on.
  - E: four threads ask **one** position everything at the same moment with nothing kept, 3,000 rounds: no wrong answer.
- **Do the tests notice?** I took the lock off the kept answers and added a counter. The builder's tests name the counter at once (two fail), but the missing lock itself gets past them, and past my C. E catches it (31 errors). The engine is right; the suite needs E (finding 1).
- **Speed**, on my machine (slower, 4 cores): 25.0 and 25.6 µs an answer on four threads, 97 and 87 on one, 800 tries a second; digests equal. The builder's 21.5 µs is believable, and the cause is as he says.
- **No slowdown, no card lost:** no engine code changed; the builder's 1,000 games are the same logs in the same time; the game jobs on GitHub took 2:33 to 3:22 minutes (0.3.93: 1:57 to 3:09, within what they vary by).
- `dist/`: every SHA256 matches.

## The builder's three questions
1. Yes, each reason is right. 2. Yes: `Copy` only reads, and C and E do it from many threads at once. 3. The goal stands as written; it is missed by a little here and by more on a slower machine, and the repair below settles it.

## The speed repair: tried, small, safe enough to open the next slice
Each check of state-based actions looks through every object of the game for tokens off the battlefield (704.5d) and commanders to offer back (704.6d). An object that changes zone is a new object with a new id (400.7), and the last check that found nothing is remembered already (`_sbaClean`). So only ids made since then need a look. Eleven lines: `notes/probes-play-ahead/sba-made-since-clean.patch.txt`.
- **7.6 and 9.5 µs** an answer on four threads (25.0 and 25.6 before), 27 on one: 2,100 to 2,600 tries a second on my machine. The same digests.
- Seeds 0 to 199: logs byte for byte the same, with a debug check beside it that does the old full walk each time and would stop on any difference. The same check through about 210 tests: state-based actions, commanders, tokens, prepared cards, previews, copies, threads. None fails.
- The full proof (1,000 games, whole suite) is the next builder's.

## Findings, none blocks (first commits of the next slice)
1. Probe E belongs in the suite, shown failing without the lock.
2. The speed repair, as above.

## For the compiler lane
Nothing new: 0.3.94 reads and checks cards as 0.3.92 does.

## For Play
`PLAYER_API.md` §4zi: imagine once for a guess, let each thread copy it. One game is never used by two threads at once, `Copy` excepted. Imagine where you answer the real game's questions. No new request kind.

## The next slices
`ENGINE-2027-01-01-stack-preview.md`, now with the two first commits and a stopping point. Its reviewer writes the ruling for the rest of group 3, from a fresh run of `tools/bucket_rank.py`.

## Cost
Build $7.89 (its own counter), this review about $6 (an estimate): about $14. The build kept to its stopping point.

## Magic scenarios to check
None: no rule of the game changed.

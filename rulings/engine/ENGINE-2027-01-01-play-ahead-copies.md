# Engine ruling: play-ahead, part two: copies, several at once, and the speed

Date: 2027-01-01 · **Built, reviewed and merged by Duet, Opus.** Follows `ENGINE-2027-01-01-play-ahead.md` and its walkthrough (§5 the *Copy* column, §6.3, §6.4, §7): **go-ahead stands**, no new walkthrough; stop and ask if the code makes you leave it.
Advances: ROADMAP "Hard bot and Deck Lab bot", step 1. Part one is merged (0.3.92: `Imagine`, no copy yet; review `ENGINE-2027-01-01-bfa333c-review.md`).

**In plain terms:** a bot can already play ahead on guessed cards, but it has to start over for every try. After this it copies an imagined game in an instant, tries many lines side by side, and we know how many it gets through in a second. It costs one build and one review. What could go wrong: two copies that disturb each other, or not being fast enough. Nothing is needed from you.

## Start from
Engine `main`, its `HANDOFF.md`, I26 and D128. Code: `src/MtgEngine/EngineImagine.cs`, `SandboxFieldTable` in `EnginePreview.cs`, `OpenStaging`. Tests: `ImagineTests.cs`.

## 1. Small things first (first commit)
1. A guess that names a card the engine doesn't support: today it is offered, and casting it is then refused. Refuse the guess instead, with the card's name; read from the guess's `Definitions` only.
2. Take the name check of `notes/probes-play-ahead/` into `ImagineTests` (its part A, a few games): no hidden card's name that the seat never saw is in the imagined state, log, questions, views or database. The leak test can't see that: its second game keeps the state's records.
3. `Imagine` itself, 1.7 to 2.4 ms: my measurement at turn 24, log of 2,700 events: making the objects anew 1.1 ms (every removal and addition edits the immutable table), finding commanders and face-down cards 0.5 ms (`CommanderDefId` sorts all objects for each commander), definitions and log about 0.15 ms each. One pass over the objects should take most of it away. Aim: 0.5 ms; report what you reach.

## 2. `ImaginedGame.Copy()`
At **any** question, in the middle of a cast too. By the walkthrough's §5 table, as a third column beside Imagine: every engine field named, what changes in place cloned, a list inside a `ReplacementTail` and its kin too. A field nobody named fails a test.
Test (§6.3): at every kind of question met, copy, play both on with the same answers: equal; play only one on: the other hasn't moved, by state, log, question and every field. An ablation that shares one list which changes in place fails by name.

## 3. Several threads
The same plays on one thread and on four: digests equal. Every static of the engine that isn't read-only data stands in a table with why it is safe; a test lists them by reflection. Known to look at: `EffectHooks._staticAmountCache` (a plain dictionary, test-only), `DslVocabulary._activatedTargets` (filled lazily), the tables kept per state, the parse caches, `_keptOver`.

## 4. The measurement
A command of the test program, `play-ahead-cost`, that only prints: four decks (`DeckGameTests.NewGame`) at four fixed seeds, the first priority question at turn 24 or later; from each, copies played 50 answers on; **on one thread and on four**; with random answers, and with answers that always act when they can. It prints a copy's time, an answer's time, tries a second, KB an answer, the share of garbage collection, and a digest of the results. Release build without the debug checks, the answering code's own time measured and taken off. The clock stays in the test program (I1).
**Goal: 1,000 tries in a second on 4 cores** (0.02 ms an answer, four threads together). Now: about 0.2 ms an answer on one core, the random player's own work in it. **Report the number; do not chase it here.** If it is missed, say where the time goes (a profile of one run, top five). The review then rules the speed slice. Never trade a rule for speed; the goal isn't lowered.

## Done when
The tests above pass; random games 0 to 999 give the same logs as 0.3.92 and aren't slower; PLAYER_API §4zi describes `Copy`; contract, checker and player folders in `relay/` (the reviewer).

## Where to stop
- **The stopping point:** sections 1 and 2 done and pushed is a slice that can be merged alone. If the session's context is past **150,000 tokens** then, write `HANDOFF.md` (what is done, what is left of 3 and 4), push, open the pull request, stop. Sections 3 and 4 go to a fresh session.
- At 150,000 anywhere else: finish the test you are on, write `HANDOFF.md`, push, stop. Part one's session went on to about 636,000, and re-reading that at each step was most of its cost.
- Run the whole suite and the 1,000 games **once**, at the end, after changing the lists that name the version.
- No bot, no scoring, no guessing strategy, no DSL change. Checklist: `notes/engine-slice-checklist.md`.

## Readings for the user
None.

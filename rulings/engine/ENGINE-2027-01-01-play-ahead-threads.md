# Engine ruling: play-ahead, part three: several at once, and the speed

Date: 2027-01-01 · **Built, reviewed and merged by Duet, Opus.** What was left of `ENGINE-2027-01-01-play-ahead-copies.md` (its sections 3 and 4; this file replaces them). The walkthrough's §6.4 and §7 hold, **go-ahead stands**, no new walkthrough; stop and ask if the code makes you leave it.
Advances: ROADMAP "Hard bot and Deck Lab bot", step 1. Merged so far: `Imagine` (0.3.92), `Copy` (0.3.93, review `ENGINE-2027-01-01-7a6aec3-review.md`).

**In plain terms:** a bot can copy an imagined game in an instant, one at a time. After this, four copies can be played side by side, and we know how many tries a bot gets in a second. It is one short build and one review. What could go wrong: two copies at once that disturb each other. Nothing is needed from you.

## Start from
Engine `main`, `HANDOFF.md`, D129, and "For the next session" in `reports/2027-01-01-267326f.md`. Code: `CopyImagined` in `src/MtgEngine/EngineImagine.cs`. Tests: `ImagineCopyTests.cs`.

## 1. First commit: one hole in the tests, no fault in the engine
The type walk reads the types that fields are declared with. It misses a list behind an interface (`AbilityRun.Effects` is an `IReadOnlyList` and can hold a `List`; two copies share it, and it is only read), and it doesn't look at what the **cloned** fields hold. Take probe A of `notes/probes-play-ahead/Probe74.cs.txt` into `ImagineCopyTests`: it follows the objects themselves from two copies and lists what both hold and could change. Allowed there, by name, with the reason: that list, and the card database.

## 2. Several threads
- The same plays on one thread and on four, from copies of one imagined game and of several: digests equal. At least 500 tries, some of them in the middle of a cast.
- **Every static of the engine that isn't read-only data** stands in a table with why it is safe; a test lists them by reflection. To look at: `EffectHooks._staticAmountCache` and `_keptOver` (test-only), `DslVocabulary._activatedTargets`, the `ConditionalWeakTable`s kept per state (`LayerMemos`, `ReadMemos`, `TokenGroups`, `EffectFacts`, `CopiesById`, `Attackers`, `BlockTable`, `Contents`), the parse caches, `EngineLastingGrants.Triggers`.
- **What copies share that is filled when first asked** and is no static: in `CardDatabase` the twelve switches (`WorkOutSwitches` fills them beforehand) and `_triggerRefs` (not filled beforehand; built whole, then set); in `TokenGroups` `_honed` and `_costers`. Same table, same question: does a second thread ever see it half made?
- `TokenGroups.TestLooked` and `TestShared` are counted by every thread in the hot path. Wrong counts do no harm, but the cores pass one cache line round. Measure with and without; keep them out of the hot path if it shows.
- Then `PLAYER_API.md` §4zi: several copies, each on a thread of its own; one copy is never played by two threads at once.

## 3. The measurement
A command of the test program, `play-ahead-cost`, that only prints. Four decks (`DeckGameTests.NewGame`), four fixed seeds, the first priority question at turn 24 or later; from each, copies played 50 answers on; **on one thread and on four**; with random answers, and with answers that always act when they can.
It prints a copy's time, an answer's time, tries a second, KB an answer, the share of garbage collection, and a digest of the results. Release build without the debug checks. Time the engine alone: record a try's answers from the log's `DecisionLoggedEvent`s, then give them to a fresh copy. Warm up first (1,500 rounds here; after 50 the times read double). The clock stays in the test program (I1). At most about a minute.

**Goal: 1,000 tries in a second on 4 cores** (0.02 ms an answer, four threads together). Now about 0.08 ms on one core, with mostly passes. **Report the number; do not chase it here.** If it is missed, say where the time goes (one profile, top five): the review then rules the speed slice. Never trade a rule for speed; the goal isn't lowered.

## Done when
The tests above pass; random games 0 to 999 give the same logs as 0.3.93 and aren't slower; no supported card lost.

## Where to stop
- **Done with 1 to 3:** open the pull request and stop. Nothing else goes in, a speed repair least of all (the two counters excepted).
- **At 150,000 tokens of context:** finish the test you are on, write `HANDOFF.md` (what is left), push, open the pull request, stop. Sections 1 and 2 can be merged alone.
- The whole suite and the 1,000 games **once**, at the end, after changing the lists that name the version.
- No bot, no scoring, no guessing, no DSL change. Checklist: `notes/engine-slice-checklist.md`.

## Readings for the user
None.

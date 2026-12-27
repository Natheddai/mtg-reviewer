# Engine ruling: the slow big boards (O-69), and Mask of Memory (O-52)

Date: 2026-12-25 · **Builder model: Opus. Reviewer model: Opus** (it reads the layer module). **No walkthrough:** no rule, no event and no DSL word changes; the design below is the whole plan. Where the code contradicts it, stop and say so.
Advances: ROADMAP milestone 3, slice 9 of `notes/engine-order.md`. Tests, process and report: `notes/engine-slice-checklist.md`.

**In plain terms:** games with many permanents get so slow that one never ended. After this they run at a normal pace and play out exactly as before. What could go wrong: an answer is kept too long, so a creature has the wrong size or ability for a moment. Nothing is needed from you.

**One build session, and not a full one.** Built on the merge of PR 54 (0.3.77).

## Done when
1. Play seed 9757 finishes. Command (mtg-play `main`, the new `MtgEngine.dll` put in place of the pinned one): `run --games 1 --seed 9757 --agents bot-v1,random-2,random-2,random-2 --rotate-agents --max-turns-per-seat 60`. With the trial it took 7 minutes on 4 cores, beside other work.
2. No result changes: the same logs for the engine's random games, and the same Play record for 9757 at `--max-turns-per-seat 14` and `20` in 0.3.77 and the new build.
3. Games of ordinary size are no slower, and allocate no more than 0.5% above 0.3.77 (games 0 to 25).

## The cause, measured
Stack samples of seed 9757, which is long (Frodo played by bot-v1, past 300 life, against one random bot that makes tokens every turn). Not a loop: the engine works the same things out again and again.

| What | Share of the time | Why |
|---|---|---|
| `KnownDefinitions` (`PlayerApi.cs`), from `CardFactsFor` | 48 to 63% while bot-v1 decides | it builds the seat's whole view for **each** card the bot asks about, and the bot asks once for each option it compares |
| `EffectHooks.LayerOf` | about 45% (inside the others) | the layer of an effect is found by comparing its name as text, for every effect, for every object, at every read |
| `StaticConditionHolds` | 65% once those two are gone | "as long as you control ..." counts the battlefield again for each object it might apply to |
| `LayerEntriesFor`, from keywords, granted abilities, "loses all abilities" | about 35% after that | the same list built several times for one object in one state |

**A trial by this reviewer** (`notes/slow-boards-trial.diff.txt`, against ae09a9e) does all four. Records of 9757 stay the same, byte for byte:

| 9757, turns a seat | 0.3.77 | trial |
|---|---|---|
| 14 | 19 s | 12 s |
| 20 | 52 s | 21 to 25 s |
| 60 | over 2 hours (Play's report) | **431 s: ends, won, replay matches** |

It was never run on the engine's tests. Use it or write your own.

**The five older seeds:** 7333, 7433, 7439, 7479 and 7491 **all end by themselves today**, on the present decks and bots (7439 in 37 s and 7491 in 64 s with the trial; 7333 and 7479 in under 30 s without it). 7433 is only long: 179 turns, 238 s with the trial. They need nothing of their own.

## Design
- **One memo for each `GameState`,** outside state and objects, as `LayerMemos` does it (I10 allows exactly that): a `ConditionalWeakTable` keyed by the state, for one `CardDatabase`. It holds, by object id: the layer entries (5, 6, 7), the keywords, power and toughness; and by source, "you" and condition: the answer of `StaticConditionHolds` outside the layer-2/4 pass.
- **Only for the state's own object** (`ReferenceEquals` with `state.Objects[id]`). Code that asks about a changed copy of an object gets a fresh answer.
- **Nobody may change what the memo hands out.** `EffectiveKeywords` returns a set of its own today; check each caller, or return a read-only one.
- **Lazy:** most states are read little. The trial makes five dictionaries for each state; that is what point 3 of "Done when" will catch.
- **The effect's layer** is settled when the entry is made, as a number that is not in the JSON (logs and hashes keep their bytes). A record compares every field, private ones too: set it at construction, never at first read, and not wrongly after `with { Node = ... }`.
- **`KnownDefinitions`:** kept while state, pending request and seat are the same. Better still: collect the ids without building the view. The view's own rules on hidden cards decide what is known, so if you do that, a test compares both ways.
- **Test-only switches** change answers without changing the state. The memo needs one switch that turns it off, like `BypassLayerMemo`, and the tests that flip an ablation in the middle of a state must not read an old answer: find them by running the suite whole and in one process, and say how you solved it.

## Cases to test
| Case | Expected |
|---|---|
| Every engine test, and the 1,000 games | as before |
| Some random games with the memo and without it, state by state, as `Test_D1Layer_MemoBypassed_SameResults` does | the same views and logs |
| "As long as you control ..." starts and stops within one resolution; a lord dies in the same check as what it kept alive (704.3) | right in each state |
| A preview on a large board, then the real game | the same (I24) |
| `CardFactsFor` just after a hidden card is revealed, and after the request changes | known at once |

**Ablation,** failing by name: the memo is kept over to the next state.

## Mask of Memory (O-52): small, include it
The Mask's controller draws, not the creature's (603.3a). **No engine code is needed:** the engine already has the trigger of an Equipment that watches its host, `"trigger":{"on":"dealsDamage","source":{"of":"permanent","relation":"host"},"combat":true,"recipient":{"of":"player"}}`. Written that way, as a triggered ability of the Mask instead of one granted to the creature, the card passes `check-card` on 0.3.77. So: change `b6a2-mask-of-memory.json`, add one test (another player takes control of the equipped creature and hits: the Mask's controller is asked, draws two and discards one), close O-52. If the test fails, leave the Mask out and say why.

## Not here
Making the bot ask less (Play's), and a faster first-ever calculation. If 9757 ends and ordinary games are no slower, stop.

## For the Builder project
- **Compiler:** Mask of Memory in the form above; until then it plays as today.
- **Play:** re-pin; seed 9757 can go back into the finish line's list (play O-29).

## Readings for the user
None.

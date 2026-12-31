# Engine ruling: life gain or draws replaced three times finish (O-87)

Date: 2026-12-31 · **Built, reviewed and merged by Duet, Opus** (pause/resume). **It rides with `ENGINE-2026-12-31-screen-facts.md` as that slice's last commit**, so it costs no session of its own; out of room there, cut it first and it becomes the next slice. The walkthrough is §2: the reviewer of the slice before ran it as a trial, and merging this file is the go-ahead.
Advances: ROADMAP goal "any card"; it opens the way for cards that double life gain or draws.

**In plain terms:** with three "you gain twice that much life instead" cards, a life-gain spell never finishes and the game hangs. With three "draw two cards instead" cards, one draw empties your library. After this both give the number Wizards says: eight times as much. Cost: about 20 lines and their tests. What could go wrong: another effect that waits for a choice loses or repeats its last part; the tests below look for that. No supported card can cause the fault today; Boon Reflection, Rhox Faithmender and Thought Reflection could, once the compiler reads them. Nothing is needed from you.

## 1. The rule
- 614.5: a replacement effect gets only one opportunity to affect an event **or any modified events that may replace that event**. 616.1f: after one is applied, the rest are looked at again.
- Boon Reflection, Wizards, 2020-08-07: "If you control three Boon Reflections, you'll gain eight times the original amount, and so on." Rhox Faithmender, 2012-07-01, says the same. Thought Reflection, 2020-08-07: "If you have three, you'll draw eight times the number of cards, and so on."

## 2. Three causes, each shown by a run on 0.3.88
All are about what still has to happen after a question of order (616.1), when the answer leads to a second such question.

| Cause | Seen | Trial fix |
|---|---|---|
| `InsteadEmissionRemainder` returns on a second pause and drops `After` and `Tail` | 3 or 4 life doublers: the spell stays on the stack and resolves again | hand the rest over as the emission's tail, as the fast path does (`RemainderTail` when it is a loop) |
| `DrawListRemainder` doesn't keep the 614.5 exclusions | 3 draw doublers: "draw a card" draws all 33 cards left | it keeps `ExcludedIds` and `Depth` |
| `SetRemainder` replaces what the inner pause had staged | "3 damage to each player" with "draw two instead of damage" and 2 draw doublers: 4 cards, not 8 | `BothRemainders`: the inner rest first, then the loop's |

`notes/o87-trial.diff.txt` is the whole trial, about 20 lines. With it: 3 doublers from 20 life and "gain 3" give 44, 4 give 68; three draw doublers give 8 for one draw and 16 for two; the case in the third row gives 8. The tests of replacement order, instead effects, leaving players, commanders, casting while resolving and combat damage pass, and seeds 0 to 25 give the same log bytes.

**Look at before writing it properly:**
- `StagedActivationRemainderStackId` walks `InsteadEmissionRemainder.After`; it must see through the two new records too.
- Each `SetRemainder` call: is there one that meant to replace what was staged? I read the calls only as a list; the report says it for each.
- The rest runs exactly once: not zero times, not twice, also when the player leaves the game during the second question (800.4a).

## 3. Done when
- Tests, each with replay from the log: 3 and 4 life doublers from 20 life, and 3 near the ceiling of one billion; 3 draw doublers with "draw 1" and "draw 2"; the third row above; a triggered ability, an activated ability and combat damage with lifelink as the source of the life gain, not only a spell; a player leaving at the second question.
- 616.1: with two doublers and one "gain 5 life instead", the affected player's order decides (from 3: 5, 10 or 20).
- An ablation for each of the three causes, failing by name.
- Seeds 0 to 999: same logs as 0.3.88.

## Hard limits
Checklist: `notes/engine-slice-checklist.md`. No new cards, no schema change, no change to which effects apply or who chooses.

## Readings for the user
None.

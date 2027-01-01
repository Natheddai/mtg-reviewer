# Engine ruling: repeat a loop N times (733.2), engine half

Date: 2026-12-31 · **Built, reviewed and merged by Duet, Opus** (a new decision type). One build session, one review session. Walkthrough: `ENGINE-2026-12-31-repeat-a-loop-walkthrough.md`; merging both files is the go-ahead. Where the code says otherwise, the rules below win and the report says what changed.
Advances: ROADMAP "Huge numbers" 4. Play builds its half later.

**In plain terms:** you do your combo once by hand, then say "again, 500 times". The engine shows what one round does, asks each opponent in turn, and plays the rounds. An opponent can say "no: on the 37th time, with that trigger on the stack, I act", and then it stops right there and they must do something. Cost: one slice. What could go wrong: a round that isn't quite the same is repeated as if it were; the engine therefore stops at the first difference. Nothing is needed from you.

## The rules
- 733.2a: the player with priority may propose a sequence of choices for all players, legal and with predictable results, without conditions, ending where a player has priority.
- 733.2b: each other player in turn order, starting after the proposer, accepts or names an earlier place where they will choose differently. They needn't say what.
- 733.2c: the game goes to the last ending point. If it was shortened, the player who has priority there must choose differently from what was proposed.

## What it does
1. **A round is something the proposer has just done:** from one of their priorities to a later one in the same step with the same things on the stack. No list of known combos (I9).
2. **Look first:** `PreviewLoop` names the rounds that can be repeated, what each does, and why one can't (I24, public facts and the asker's own).
3. **Propose:** a round and a number, 1 to 10,000.
4. **Answer:** every other living player in turn order, `LoopAnswerRequest`: accept, or stop at round r, place p; later players see and can only shorten the new end.
5. **Play:** the engine makes the same choices again, each through the ordinary path, never by arithmetic. So triggers, state-based actions and replacement effects happen as always.
6. **It ends** at the last round, at the named place, or at the first thing that differs: a question, stack item or place that the first round didn't have, a choice that can't be made again, a player leaving the game. Then the game goes on as usual from there, and a `LoopEndedEvent` says how many rounds and why.
7. **Not offered:** a round with a die, a shuffle, a random choice, a look at or search of a library, or a choice made by another player. Drawing cards is allowed; the preview tells only how many.

## Done when
- **Same as by hand:** for each test loop, 50 rounds by proposal and 50 by hand give the same view for every seat and the same log, apart from the answers, the loop's own events and the sequence numbers.
- **Interrupts:** the first, a middle and the last place; two opponents who both shorten; the one who stopped may not pass if they can do anything else; their instant resolves before the trigger it answers.
- **It stops by itself:** mana runs out, a trigger that starts at a life total, a player dying in round 20 of 50, a library running out.
- Hidden cards: proposal, preview and places are the same whatever the others hold.
- Objects that change: a token made and sacrificed each round, a card that returns as a new object, one of ten like Treasures each time.
- An ablation failing by name for: a difference ignored, a place ignored, a pass allowed after stopping.
- **Speed:** 1,000 rounds of an ability with one trigger, four players, small board: 2 s. Report 1,000 rounds with 1,000 tokens in play. Random games: no slower, seeds 0 to 999 the same logs.
- A player folder; `PLAYER_API.md` says what the page gets.

## First commit: what the last reviews left
- Findings 1 to 3 of `ENGINE-2026-12-31-21f6c34-review.md`.
- **21 cards wait for this:** `QualityMatches` passes `full: true`, so an activated ability can target by power, toughness or mana value. Cause, cards and the trial: `rulings/compiler/COMPILER-2026-12-31-3a82d78-review.md`. Test on the offer, the choice and the check on resolution, and make `check-card` use such an ability.

## Out of this slice, say so in the report
Loops over several steps or turns (extra combats); a loop of only mandatory actions being a draw (733.4, 104.4b); loops shared by two players (733.3); jumping ahead by arithmetic.

## Hard limits
Checklist: `notes/engine-slice-checklist.md`. No new cards, no schema change. Nothing is computed for a game in which nobody proposes, beyond a mark at each priority answer.

## Readings for the user
None.

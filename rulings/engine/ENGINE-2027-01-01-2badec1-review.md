# Engine review: repeat a loop N times, and 21 cards' targets (0.3.90, PR 71)

Verdict: approve. Head `2badec1` (code `2a141a9`), merged as `1bd2ae0`. Ruling: `ENGINE-2026-12-31-repeat-a-loop.md` with its walkthrough. New: O-89 (the limits of loops, D126).

## Checked
- CI green on the head (suite, surface, four game shards, `test`, dist-check, lint); no new warnings. The whole `src` diff and the new tests, read. Rules 733.1 to 733.6 read in the 2026-11-06 text: the numbers in the ruling are the current ones.
- **The same as by hand, with real cards.** My own probe, not the builder's: every supported card with an ability that doesn't tap (723) was put on a board with four random cards that have triggers; 656 could be used there, and 277 rounds could be repeated, 5 times each. A second copy of the game got the same answers one by one, as ordinary answers: state, each of four seats' views, the next question and every event were equal. The same in 14 random games the builder didn't run (about 1,400 loops, nearly all of mana abilities).
- **Every place to step in.** In those loops the other players had priority 1,486 times by hand, and each time was a place the proposal had offered. 234 loops were stopped at a random place by a random player: always there, with that player to act and a pass refused. "Has to act" is 733.2c: a choice other than the one proposed.
- **Nothing hidden:** the preview runs on what the proposer may know; the others get names of public objects and numbers only. The places come from what everybody saw.
- **The 21 cards:** each one's ability and number compared with the print; `check-card` uses them on a creature that fits and refuses one that doesn't. All 5,405 entries of the compiler's next build through 0.3.89 and 0.3.90: 23 differ, the 21 and two artifacts with the same fault. No card lost.
- **The three checklists** the builder changed after its full run now name the new question, field and readers. None was loosened.
- **Ablations of my own:** ids counted from the first round instead of the current one, and the last player never asked, fail tests by name. One did not (finding 4).
- `dist/`: every SHA256 matches.

## The 1,000 Treasures
Nothing in the loop: a round by hand took longer. **Cause:** `WholePlan` in `EngineAffordable.cs` works out which sources to suggest by leaving out one source at a time and checking all the others each time, so 1,000 Treasures cost 1,000 checks of 1,000 (85 of about 145 ms a round); the rest is listing each Treasure apart, three times. Ordinary turns pay the same price at every offer.
**Repair, tried:** find the next source that must stay by halving. Same plan in 91,000 payments of 160 random games. A payment by hand goes from 87 and 100 ms to 9 and 31, a repeated round from about 145 to between 50 and 100. It is small and helps every big board, so it goes first in the next slice: `notes/payment-plan-trial.diff.txt`. It didn't block: nothing got slower than before.

## Findings, none blocks
First commit of the next engine slice.
1. The repair above.
2. **Fewer than three more.** With mana for two more rounds, "2 times" is refused ("it can be done only twice more"). Allow as many as the preview managed.
3. **Chance that starts later.** A die, coin, shuffle or random choice that first happens in a later round doesn't end the run (733.2a). No supported card does it. End the round there.
4. **No test** notices when "one just like it" takes a tapped one for an untapped one.
5. `HANDOFF.md` says v0.49 is still open. The compiler has taken it: new shapes are v0.50.

## For Play
`relay/engine-player-0.3.90/`, `PLAYER_API.md` §4zh. **One new request:** `LoopAnswerRequest`; a bot answers with neither round nor place. `ProposeLoop` is never in the list of actions, so nothing changes until the page offers "Repeat". A seat with `MustAct` can't pass: auto-pass must stop there. The last answer plays all the rounds at once; show that it is working.

## Magic scenarios to check
The report's three behave as written. Besides: a round that uses a Treasure takes another Treasure next time, never the land you kept; when the Treasures are gone it stops and asks you.

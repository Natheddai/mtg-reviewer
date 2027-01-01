# Review: Play PR 34, fixes slice (newest engine, findings, search messages, replay)

Date: 2026-12-31 · Head `4c3bd6b`, merged `5c3fdc8` · Ruling: `PLAY-2026-12-31-fixes-engine-and-replay.md` · Reviewer: Sonnet.
**Verdict: approved.**

## Checked
- CI 51 of 51 green; real Windows `verify` 0 faults; bot 961/1000 (seeds 16000-16999, bar 70%).
- Engine copy is byte-identical to `relay/engine-player-0.3.87/`.
- Read the whole source diff. "In effect now" (Brave the Elements) and the no-target message (Swords to Plowshares) looked at in the browser in a real game position: both read right, no page errors.
- `--replay` and the refusal of another version have a test that compares the file byte for byte.

## Deviations accepted
- The colour of mana made is left out of the log: it is chosen at nearly every payment.
- Engine 0.3.87, not 0.3.88: 0.3.88 merged after the build started. The re-pin is now the first part of screen B.
- Screen A notes 2 and 4 (empty and crowded opponent panels) stay open for screen B.

## Not blocking, carried into screen B
- Brave the Elements and Feat of Resistance print "@chosen:color" on the card face; fixed in engine 0.3.88.
- A colour on a permanent may show as its letter: check and use the word.

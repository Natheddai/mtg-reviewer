# Review: Play PR 36, screen C (land piles, mana shown, In effect now, Skip)

Date: 2027-01-01 · Head `7ce0ef3`, merged as `34954ed` · Ruling: `PLAY-2027-01-01-screen-c-lands-and-mana.md` · Reviewer: Sonnet.
**Verdict: approved.**

## Checked
- Source diff read (page, server view, prompts, tests, the verify script); `engine/0.3.89/` byte-identical to `relay/engine-player-0.3.89/`, sums pass.
- `tools/verify/screen.mjs` on the published page (Linux): 0 faults, normal and Large text; screenshots looked at.
- One real game played to turn 32 with no page error. Floating mana: tagged piles are not counted twice.
- CI on `7ce0ef3`: all 51 checks green. Not run here: the .NET test suite (CI runs it).

## Failed once, cause not found
The first run of `play (games)` (real Windows) had 1 fault: `moves away from the pointer` on a Spire Garden card (vrondiss, seed 3). The re-run of the same commit was green, but played a different path (649 clicks, not 1239), so it did not retry that moment. A Linux replay did not show it (it had one 30 s wait for the bots instead; `main` waited 25 s on the same seed). It may come back; the play speed slice makes the fault name what covered the card.

## Not blocking
1. Every land is drawn tan (Plains, Mountain and Forest too), unlike picture 1; older than this slice. In the "Resolve all" ruling.
2. With Large text on a full board, opponents' panels show only facts and mana until scrolled.
3. "In effect now" drops below the fold when the stack holds many items.
4. Engine ask (builder): Outpost Siege's Khans/Dragons choice is not in `Chosen`; in the stack preview ruling.

## Next
`PLAY-2027-01-01-resolve-all.md` needs `rulings/engine/ENGINE-2027-01-01-stack-preview.md` first. Before it (user, 2027-01-01): the creature type picker, then `PLAY-2027-01-01-play-speed.md`.

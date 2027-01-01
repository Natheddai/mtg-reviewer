# Review: Play PR 40, card art (0.19.0)

Date: 2027-01-01 · Head `63bbbc2` · Ruling: `PLAY-2027-01-01-card-art.md` · Reviewer: Sonnet.
**Verdict: changes needed (one blocker). Not merged.** Fix round: a fresh Sonnet thread on the PR's branch, then a short review of the fix diff.

## Blocker
"Card you point at" cuts off the bottom of the picture, where the artist and copyright are. Measured here with the real download at 1920x1080: the picture ends at y=1089 at normal and y=1114 at Large, the panel at y=1072. A real browser window is shorter than 1080, so it is worse there. This breaks the spec's limit (`docs/SCREEN.md`: "artist and copyright visible on the full card") and ruling item 2. The panel scrolls, but the card must show whole without it.

**Done when:** the pointed picture is wholly inside the panel and the window at 1920x1080 and at a 1920x950 window, normal and Large, for a card in hand, a permanent with gained facts and a two-faced card (both faces may share the height or scroll, but the first is whole); `screen.mjs` with pictures checks it and fails without the fix.

## Fix in the same round (small, not blocking alone)
With a picture, a card whose spell has no legal target is labelled "✕ not a target". It reads as if the card were being targeted and refused: Bofur in hand at upkeep showed it because only its adventure lacks a target. Say what is meant (for example "✕ no target now" on the table and hand, "✕ can't pick" on a picker tile).

## Checked
- Source diff read (`CardArt.cs`, server, page, moves, CSS, INVARIANTS P7, `screen.mjs`); `engine/` and `decks/` untouched.
- **The real download was run here:** 291 pictures, 27.5 MB, none left plain, as the report says.
- **Full table with real pictures, looked at** (games driven to turns 18, 27 and 34, normal and Large): pictures whole on table and hand, names readable, land piles show every name, attached cards show names. Small-card picture text is not readable, as expected; the pointed panel is where it is read, hence the blocker.
- A download start from another website is refused (403 with a foreign Origin, 415 for a plain form).
- `--only art`: 12 passed, 0 failed. Ablation: without the picture-host check the "another host" test fails.
- CI at `63bbbc2`: 45 check-runs green, 4 still running at writing (`rest` and `play (games)`); no new warnings in the 45. Read CI again on the fix head.

## Not blocking, for the next Play slice
- Nothing was downloaded from Scryfall on Windows. The user's first try is that test.

## Re-review of the fix: approved and merged
Head `88c0632` · merged as `825fcad` (PR 40) · Reviewer: Sonnet · only the diff from `63bbbc2` was read.
- **Blocker fixed.** With the real Scryfall pictures, at a turn-30 board, up to 22 cards pointed at in each of 1920x1080, 1920x950, 1536x730 and 1366x660, normal and Large: no picture cut, artist line in view. Drawn 373px high at full size, 290px at 1536x730, 220px at 1366x660.
- The labels now read "✕ no target now" and "✕ can't pick". No test asserts the wording.
- CI at `88c0632`: 30 check-runs green, 2 skipped, 0 new warnings.
- Not blocking: while a card is pointed at, the stack list and log are shorter (as low as 90px and 110px); both scroll. The "Resolve all" stack line must stay readable in that height.

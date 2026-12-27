# Review: Play PR 23, CI under 40 minutes (head `ad2d6b5`)

**Verdict: approved and merged** (`47addf4`). Date: 2026-12-26. Reviewer: Sonnet, one session, which did not build it. The CI part (§1, O-30) of `PLAY-2026-12-25-sixteen-cards.md`; the rest of that ruling is the 0.8.0 PR. Code head `3bfb4b6`; `ad2d6b5` adds only the report and `HANDOFF.md`.

## Checked
- **Time:** all checks on `ad2d6b5` green, 23 min from first job start to last end. With the finish line (dispatch and PR runs on `3bfb4b6`, side by side) 33 min. Before: 160 min.
- **Tests:** same `Test(` registrations as main; `--list` of the four parts equals the full list (140, none twice). CI logs: 140 passed per system before; after, 105 + 33 + 1 + 8 coverage slices of 12-13 games, 0 failed, no skips.
- **Checks:** the 100-game run, the three cross-system compares, docs-lint and triggers unchanged. 100-game records equal main's (`330f8777…`).
- **Finish line:** same seeds 11000-11999, 20 shards of 50; records equal PR 22's 8-shard run byte for byte (`c11db061…`), 940/1,000. `join` orders by seed and refuses a gap or a double.
- **`SeatFacts` (product code):** keyed by the seat's own handle, keeps only answers the engine gave that seat, never "unknown"; `CardFacts` is printed data by definition id (`PLAYER_API.md` 2a), so nothing goes stale and no seat gets another's cards. Callers name only definitions in the seat's view or request.
- **`verify-windows`:** the two jobs together run every step the one job ran; 0 faults each.

## Carried to the 0.8.0 PR (not blocking)
- `mtg-play-windows` is now uploaded by the `games` job alone, so it is published even when the `rest` (break-it) job finds faults. Before, any fault held it back. Upload only after both pass; fix the matching line in `.claude/skills/verify/SKILL.md`.
- Engine ask (from the report): `PlayerSeat.CardFacts` builds the whole view on every call.

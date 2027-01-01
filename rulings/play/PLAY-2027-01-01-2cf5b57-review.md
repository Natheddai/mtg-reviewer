# Review: Play PR 35, screen B (token piles, attack by number, hand sorting, Skip)

Date: 2027-01-01 · Head `2cf5b57` (slice `2b6cf6d`, fix `2cf5b57`), merged as `a2d00ab` · Ruling: `PLAY-2026-12-31-screen-b-crowds.md` · Reviewer: Sonnet.
**Verdict: approved.**

## Checked
- Source diff read (page, prompts, both bots, new tests, the verify script).
- `--only "screen B"`: 4 of 4. 1,000 tokens: declare 0.07 s, next action 0.05 s.
- `tools/verify/screen.mjs` on the published page (Linux): 0 faults, normal and Large text; screenshots looked at.
- Own probe: blocking with a pile splits across three equal attackers; too large a number is refused with words; "select up to 3" works with piles; 3,000 tokens draw in 26 ms.
- CI on `2cf5b57`: all jobs green, cross-os identical, real Windows verify 0 faults (screen check included).

## Fixed in review
On `2b6cf6d`, finish-line shard 7 failed: seed 17386, random-2 picked two targets for one opponent when retargeting a copy. `main` failed the same game the same way, so it was older than this slice. Every agent now keeps the old targets after such a refusal (new versions), with a test. The finish line does not rerun on a push: 19 of 20 shards passed on `2b6cf6d`, no joined 1,000-game win rate for this slice; the next run starts at seed 18000.

## Not blocking
1. As ruled, Skip stops at every opponent spell without a target, so it stops often, and pressing it again while that spell waits stops at once. Both are in the screen C ruling.
2. Skip passes a spell that targets only a card in a graveyard (the ruling's wording).
3. Screen A notes 2 and 3 (empty opponent panels; a tapped attached card) are carried to screen C.

## Next
`PLAY-2027-01-01-screen-c-lands-and-mana.md`.

# Engine review: numbers never flip (0.3.86, PR 67)

Verdict: approve. Head `c4d4f30`, merged as `cbcba44`. Ruling: `ENGINE-2026-12-31-numbers-never-flip.md`. This project's last engine slice: Duet owns `mtg-engine` from this merge.

## Checked
- CI green on the head (test, suite, surface, four game shards, dist-check, lint); no new warnings.
- The source diff, read whole, and my own search for sums that do not go through `Numbers`: none missed.
- The 17 new tests pass. With three sums put back to plain 32-bit (marked damage, "damage equal to", red mana), four of them fail by name.
- 3 random games with the four decks on 0.3.83 and 0.3.86 (seed 2000): the same records apart from the version.
- `dist/` player and checker folders: every SHA256 matches.

## Doubling: covered, except three at once (O-87)
- Tested near the ceiling: one and two life doublers, and counters doubled twice.
- **Three or more life-gain doublers never finish: older than this pull request.** The same probe on `4b4405e` and on `c4d4f30`, casting "gain 3" from 20 life:

| Doublers | Both versions |
|---:|---|
| 1, 2 | finishes at 26, 32 |
| 3, 4 | gains 24, 48 again and again; the spell stays on the stack (stopped after 38 to 40 questions) |

- Each gain is the right size (3 × 8, 3 × 16). Starting near the ceiling with three, 0.3.86 stops at exactly 1,000,000,000; 0.3.85 goes past it.
- Cause: `Engine.cs`, `case InsteadEmissionRemainder`: after `RunEmission` pauses for a second order question it returns without keeping `ier.After` and `ier.Tail`. By reading, not by test: draws and damage turned into something else take the same path.
- No supported card reaches it: none of the 303 deck cards replaces life gain, draws or damage that way, and the life-gain doublers looked up (Rhox Faithmender, Boon Reflection and others) are unsupported.
- **For Duet:** its own small slice, Opus, walkthrough (pause/resume), before any card that replaces life gain, draws or damage with something else is supported. Tests: 3 and 4 doublers finish once (20 to 44, 20 to 68), also near the ceiling, with replay; one for draws and one for damage.

## Not blocking
- Making tokens, drawing and rolling dice still go one at a time, so a huge count ends in memory or time, not at the ceiling. Timings: `ENGINE-2026-12-31-identical-tokens.md`.

## Not checked
- CR numbers against the rules text (they agree with memory only).
- Larger bot runs on 0.3.86: a 60-game run was cut by my time limit before it wrote anything.

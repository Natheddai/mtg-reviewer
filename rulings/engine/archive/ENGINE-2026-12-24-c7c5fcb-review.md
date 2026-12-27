# Review: engine PR 44, left-over cards 1 (heads `c7c5fcb`, `75b1094`)

**Verdict: approved after one fix, and merged** (`263bffd`, head `75b1094`). At `c7c5fcb` four cards that worked on 0.3.66 could not be loaded any more (R1); `e1ad397` fixes that. The three new cards and the suggested payment were right the first time. Date: 2026-12-24. Reviewer: Opus, one fresh session (Duet), which did not build it. Ruling: `ENGINE-2026-12-24-left-over-cards.md`, slice 1, with the modes and {X} rulings and walkthroughs it names. Engine 0.3.67, DSL v0.44 (still open), D101, O-70 new, PlayerApi 1.23.0.
CI, all jobs green, the 1,000 random games included, at both heads (`75b1094`: 1,725 tests, https://github.com/Natheddai/mtg-engine/actions/runs/51664371182). CI had no test with one of the four cards, so it could not see R1; now it has.

**In plain terms:** Winds of Abandon (Frodo, Slow Samurai), Kentaro (Slow Samurai) and Prismatic Strands (Frodo) play by the rules. A new word in the card format had also changed how four older cards are read, and the engine refused them; that is fixed. None of the four is in the user's decks. The new cards count in the deck lines after a compiler slice on DSL v0.44.

## R1, found at `c7c5fcb`, fixed in `e1ad397`
**Banisher Priest, Fairgrounds Warden, Trapjaw Tyrant and Stasis Snare were refused.** All four say "exile target creature an opponent controls until … leaves the battlefield" (610.3). Winds of Abandon brought the word `targetCreatureYouDontControl`, and `ReduceEffects` (`DslV06.cs`) put it in place of the selector that the "until … leaves" path needs. Checker and loader then disagreed.
**The fix** keeps the selector whole for every such target. Checked: the two commits hold that one condition, the test from the probes file (part 1), the rebuilt `dist/`, the code map and a report note, and nothing else. All supported cards compared again, 0.3.66 against the new build: **none differs.**

## Checked
- The whole `src/MtgEngine` diff against the rulings, the walkthroughs and the CR; the new tests; the changed old tests; D101. The three card files against the stored card texts, and all 13 Wizards rulings on them.
- **`WaysToCast` against the start of a cast** (the builder's first question): one list feeds the offer, the check, the price and the question; each way is judged with its own targets. Right, also with nothing to target, a cost increase, the commander tax and three ways at once.
- **The least life:** 700 random boards (8 costs, up to 4 sources with one or two colours, mana in the pool, 1 to 9 life) against every way to tap and pay: offered and refused rightly every time, and the least life taken in 695. The other five are R3.
- **Still quick:** 40 attackers with 32 sources: 38 ms to ask, 7 ms to pay (57 and 11 before); 100 attackers with 90: 298 and 13 ms.
- **Flashback's exile:** at the one place where a spell leaves the stack; resolved, countered, with a replacement that sends it to a hand, and copied.
- **The land searches:** a searcher leaves, the caster leaves while another player searches, finding fewer or nothing: the others go on, the lands enter together. **Tokens and a commander** (not tested by the builder) count: played here, right; the test is in part 2 of the probes.
- **Prismatic Strands in combat,** played here: attackers of the chosen colour deal nothing, also a two-coloured one; the white ones do.
- **The changed older tests:** eleven name the version. The twelfth now expects **no** targets after "overload" is chosen, and still the printed number otherwise: that is the rule (702.96b), not a test bent to fit. `AttackCostManyTests` expects 32 sources in place of 30: that is the change the ruling asked for.
- **Older cards:** every card the compiler counts as supported, 0.3.66 against 0.3.67. At `c7c5fcb`, with the 4,290 of compiler `7a002ab`: four differed (R1). At `75b1094`: none, and none of the 4,383 of compiler `72270b2` (C11) either.

## Findings
| # | Finding | Supported card? | Goes to |
|---|---|---|---|
| R1 | Four older cards refused, above | Yes, four; none in the user's decks | fixed in this pull request |
| R2 | With Kentaro, a Samurai spell with {X} in its own cost asks for X and gives any X up to 1,048,575 for nothing. X can only be 0 (107.3b) | No: no such card is printed | step 0 of the next slice, with its test |
| R3 | A cost with both a {W/G} and a {W/P} symbol: the suggested sources pay all of it, but the payment then takes 2 life | No: no card in the format has such a cost | recorded; not worth a step |
| R4 | The slice's text replacement also changed an old changelog entry (0.3.x, gate 2: "CI skips `reports/`+`rulings/`") | – | step 0 of the next slice |

## The report's Magic scenarios
All three are right.

## Generality
Overload works for any instant or sorcery whose effects have one target each, flashback for any plain mana cost or "tap an untapped [permanent] you control". The refusals are named: beside modes, a gift or {X}, both on one card, other costs. "Pay its mana value" takes any spell filter.

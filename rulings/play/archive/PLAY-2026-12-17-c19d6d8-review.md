# Play review: part B (0.1.12) + bot v1 step 2a (0.2.0), PR 13, head c19d6d8

Reviewed after step 2a, as the user asked (2026-12-17: "Review after 2a"). Builder ran on Opus, not the ruling's Sonnet (the reports say so); no effect on the verdict.

## Verdict
**Approved. Merged as a merge commit by the reviewer.**

## Checked
- 13 commits from 18001a7. Rulings in `rulings/` are byte-equal to mtg-reviewer, except `PLAY-2026-12-17-credit-rules.md` and `CLAUDE.md`, which equal the reviewer's 388197a: the Skills line (added later, 99953f8/026a9f0) is missing. Follow-up 1 below.
- CI on c19d6d8, push and pull request: build-test-run (ubuntu-latest), build-test-run (windows-latest), cross-os, docs-lint all success.
- Re-pin: engine/0.3.40 equals relay engine-player-0.3.40 (files and SHA256SUMS); engine/0.3.39 removed. tools/state-budget/state_budget.py byte-equal to the reviewer's tool. Size check on the head: HANDOFF.md 7003/10000, 0 problems.
- Part B (`reports/2026-12-17-f0c4224.md`): §6 items 1–6 each have a named test; goldens change only in engine and agent versions (plus one logDigest); baselines within noise.
- Step 2a (`reports/2026-12-17-3e3aa2a.md`): bot-v1 0.9.0, profile default@1.0.0, --profile, RECORD.md profile line, play 0.2.0, record schema unchanged. Tests §9 1–9 and 16–23 run; 10–15 print PENDING (combat). The combat stand-in (`CombatStandIn` in `BotV1Agent.cs`) is exactly the ruling's rule: every offered attacker but the bot's own commander attacks the §5 step 1 defender, no blocks, no random stream. 100 games: bot v1 41/100 (95% 32–51%), 0 rejections, 0 replay failures, cross-OS byte-identical.

## The builder's readings: both accepted
1. A refused target that the agent follows up (retry or cancel) is P5's follow-up exception, counted in `summary.json` (`targetRetries`, `cancels`), not a rejection. Accepted, as with menace.
2. random-2 1.2.0 drops a plan whose next step or action is no longer offered (seed 3, a Treasure's trigger). Accepted; the agent version bump covers it.

## The equip guard
bot-v1 equips each Equipment at most once a turn. It works around an engine fault (O-23, below), is declared and tested, and stays until the engine is fixed; step 2b removes it only if the engine fix has reached Play by then.

## Engine findings (for the next engine ruling after the combat preview)
- O-23: with all lands tapped, Tarrian's Soulcleaver's equip was offered as payable again and again (about 80,000 events in one turn, seed 10), and Dáin, an untapped creature the bot controls, was never among its targets.

## Follow-ups, first commits of step 2b
1. Copy `rulings/play/PLAY-2026-12-17-credit-rules.md` and `rulings/play/CLAUDE.start.md` (as `CLAUDE.md`) again from mtg-reviewer main, verbatim (adds the Skills line).
2. O-24: Frodo's tall style equips the commander, which the stand-in keeps home; check Frodo's win rate once combat is real.

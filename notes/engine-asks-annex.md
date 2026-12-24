# Engine ask: Norn's Annex runs out of memory (Play O-28)

For Duet, first in the engine order (`REVIEWER_STATUS.md`, Sir 2026-12-24). Reported by the Play builder on engine 0.3.60; Play's `HANDOFF.md` O-28 records it on PR 20's branch.

- **Fault:** with Norn's Annex ({W/P} per attacker) and many attackers, `GameEngine.RequestAttackCost` calls `ManaCost.Resolutions()`, which lists every way to pay (2^attackers), and the process runs out of memory at about 10 GB.
- **Repro:** mtg-play CLI, seed 7389, agents `bot-v1,random-2,random-2,random-2`, `--rotate-agents`, max turns per seat 60, decks `7a002ab`.
- **Then:** the fix goes to `relay/`, Play re-pins to it and runs the full finish line on fresh seeds. That run must complete before the 275-card build.

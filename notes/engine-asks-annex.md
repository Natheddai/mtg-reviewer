# Engine ask: Norn's Annex runs out of memory (Play O-28)

For Duet, first in the engine order (`REVIEWER_STATUS.md`, Sir 2026-12-24). Reported by the Play builder on engine 0.3.60; Play's `HANDOFF.md` O-28 records it on PR 20's branch.

- **Fault:** with Norn's Annex ({W/P} per attacker) and many attackers, `GameEngine.RequestAttackCost` calls `ManaCost.Resolutions()`, which lists every way to pay (2^attackers), and the process runs out of memory at about 10 GB.
- **Repro:** mtg-play CLI, seed 7389, agents `bot-v1,random-2,random-2,random-2`, `--rotate-agents`, max turns per seat 60, decks `7a002ab`.
- **Then:** the fix goes to `relay/`, Play re-pins to it and runs the full finish line on fresh seeds. That run must complete before the 275-card build.
- **Fixed in engine 0.3.66** (merge `e047260`, `relay/engine-player-0.3.66/`; `ENGINE-2026-12-24-a3be3f9-review.md`). Seeds 7389 and 7349 pass the point where they ran out of memory; neither was run to its end. For Play: `AttackCostRequest.Suggested` can take the payer down to 0 life although it has mana left (engine: step 0 of `ENGINE-2026-12-24-left-over-cards.md`). Until then a bot should add the sources it can spare, or not make that attack.

# Engine ruling: offer a spell that only restricted mana can pay for

Date: 2026-12-28 · **Builder model: Sonnet. Reviewer model: Sonnet.** One build session and one review session. No walkthrough (no new kind of rule, no new decision type). Counts as an engine slice for milestone 4's cost comparison.
Advances: ROADMAP milestone 5 (known faults closed before friends play).

**In plain terms:** today a Dragon that only Crucible or Haven of the Spirit Dragon can pay for is not marked as castable until you tap the land first. After this it is marked, and the computer players can cast it. The Crucible may stay as it is today if counting it needs more than this small job. Cost: one build and one review. What could go wrong: a card is marked castable and then cannot be paid for. Nothing is needed from you.

## Goal
The "can this be cast or activated" check counts mana sources that carry a spending restriction (CR 106.6), for what the restriction allows (mana abilities are activated while paying, CR 601.2g). This is the carried item L2 (`rulings/engine/archive/ENGINE-2026-12-12-8b49347-review.md`); background: `ENGINE-2026-12-24-fa3fc83-review.md`, "A Dragon that only the Crucible can pay for".

## Done when
- With only the restricted source able to supply the mana, the spell or ability is offered and can be paid to the end, for: Haven of the Spirit Dragon (Dragon creature spell), Crucible of the Spirit Dragon (storage counters; Dragon spell and a Dragon's ability on the battlefield), and Fíli and Kíli, Joyous (Dwarf, Equipment and Saga spells).
- The same sources give **no** offer for anything their restriction forbids (a non-Dragon; a Dragon card's ability in the graveyard: "a Dragon's ability" means a permanent, CR 109.2).
- Every offer the new check makes can be completed: no paid-for rejection in the short random run, and a test where two spells compete for one restricted source.
- The result says which restricted or combination sources are still not counted, if any.
- Slow boards do not come back: the check's cost on the large-board tests and seeds is reported before and after.

## Hard limits
- No per-card code (I9); a preview never changes the game (I24).
- The card format (DSL) does not change. If it must, stop and report.
- **Haven and Fíli and Kíli first. The Crucible is optional:** its mana needs X storage counters and a colour mix, which the planner skips today. Count it only if paying needs no new question, no change to pause/resume staging and no option per colour mix; otherwise leave it as it is and say so.
- **If even Haven and Fíli and Kíli do not fit one session, stop with the report and no half change.** Play then ships without it (`PLAY-2026-12-31-fixes-engine-and-replay.md`).
- Checklist: `notes/engine-slice-checklist.md`.

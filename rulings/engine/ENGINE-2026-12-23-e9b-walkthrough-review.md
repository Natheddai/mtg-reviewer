# Review of the E9b walkthrough

Date: 2026-12-23 · Reviewed: engine `dfd61cf`, `docs/walkthroughs/2026-12-23-e9b-triggers-mass-effects.md`, against `ENGINE-2026-12-23-e9b-triggers-mass-effects.md`, the CR text of 2026-11-06 and the official card rulings.

**Verdict: APPROVED WITH CHANGES.** Code may start in a fresh thread. No second walkthrough is needed; the slice review checks the list below. Nothing for Sir to decide.

## Required changes
1. **Oathkeeper's exile never looks in the graveyard (400.7, 400.7e).** The walkthrough stamps the host as the trigger object for row 11. The existing `DiedCard` case (`EngineZoneReturns.cs:85-90`) follows a trigger object into the graveyard, which row 10 needs and row 11 must not do. Row 11 acts only on the same object still on the battlefield. Test: both die together, a non-Samurai creature stays in the graveyard and is not exiled; a host that left and came back in response is not exiled.
2. **Oathkeeper's return: always triggers, checks on resolution.** The "if" doesn't directly follow the trigger event, so 603.4 doesn't apply. Read the card's subtypes through the characteristics view of the graveyard object (I21), not the raw printed line. Test: a creature that was a copy of a Samurai, whose own card isn't one, doesn't return.
3. **Ori counts only its own victims.** The log count must also require that the moved object is one of the matched permanents. Something else destroyed by a replacement under the same cause is not "destroyed this way". A destruction replaced by something that isn't a move counts 0.
4. **Ten poison and zero life are one check (704.3).** Every player losing to 704.5a or 704.5c in the same check loses at the same time. Test: proliferate takes two players to ten together; one player at ten and another at 0 life together.
5. **Proliferate is one action (701.34a).** Read all counts before the first counter event, and run state-based actions and place triggers only after the last. A duplicate, unoffered or departed choice is a rejection (I15), with a test. Test: +1/+1 and another kind on one permanent.
6. **Hammers is not "built in full".** Under 608.2h and 702.116a, myriad still copies a Hammers that left the battlefield, from last known information. D78 makes no copies. That limit may stay (copy code is outside this slice), but list it as a known limit in the card table, the report and the manifest's or DECISIONS' limit text, with a test pinning it.
7. **What is left out is refused by name.** State in the report, with a check, that a planeswalker card is refused by the loader, so "defending player" can't be wrong silently (508.5). Changelings: a card with the changeling keyword must be refused by name, not loaded as a non-Samurai (702.73a). If either isn't so today, report it as a finding.

## Checked and correct
| Point | Rule | Result |
|---|---|---|
| Ori counts permanents that went to another zone | Wizards ruling 2024-11-08, same wording | Correct; the matched number isn't used |
| Proliferate: chosen on resolution, any number, none allowed, opponents included, battlefield only | 701.34a, ruling 2024-11-08 | Correct |
| Hammers: separate optional targets, each rechecked against the opponent it was chosen for | 115.6, 603.3d, 608.2b | Correct |
| Auron: second ability only if a counter was put; target chosen then | 603.12, ruling 2025-06-06 | Correct |
| Auron: power compared both when the target is chosen and on resolution, last known power if Auron left | 608.2b, 608.2h | Correct |
| Auron gone after the second ability triggered: nothing exiled; later return under its owner's control | 610.3b, 610.3c | Correct |
| Auron removed from combat: same defending player | 508.5 | Correct |
| Michiko: any damage, once per source per damage event; the source's controller chooses on resolution, no target | 120.3a, 701.21a, rulings 2005-06-01 | Correct |
| Oathkeeper and creature die together: both trigger, a Samurai card returns, the exile finds nothing, in either order | 603.10a, 400.7, 400.7e | Correct, given change 1 |

Scope: no casting, activation cost, layer or replacement change is designed. `EngineActivated.cs` is shared with E9a: E9b stays in `AbilityRun` and the runner cases. If change 3 or 6 seems to need replacement or copy code, stop and say so.

Not checked: the probe results were read, not rerun, and no code was run.

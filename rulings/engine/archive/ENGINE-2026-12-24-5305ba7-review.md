# Review: engine PR 37, ward as a triggered ability, and Esper Sentinel (head `5305ba7`)

**Verdict: approved and merged** (`9bdeb6e`). Date: 2026-12-24. Reviewer: Opus, one fresh session (Duet), which did not build it. Ruling: `ENGINE-2026-12-24-ward-trigger.md`, walkthrough `notes/ward-walkthrough.md`. Engine 0.3.60, DSL v0.42 (open), D94, INT-59, PlayerApi 1.16.0.
CI at the head, all green: 1,517 tests (1,507 in `suite`, 10 in `surface`), 1,000 random games, `dist-check`, `lint` (https://github.com/Natheddai/mtg-engine/actions/runs/51561991139).

**In plain terms:** you may now always target a creature with ward. Ward goes on the stack, and you pay or your spell is countered. Brotherhood Regalia, Thorin Oakenshield and Thran Power Suit follow the rules now, and Esper Sentinel (Slow Samurai) is new. It counts in the deck line after the next compiler slice.

## Checked
- The whole `src/MtgEngine` diff against the walkthrough, `docs/INVARIANTS.md` and the CR (702.21a, 118.12a, 118.3, 601.2c, 603.3d, 701.6a-b, 707.10a, 800.4a, 800.4f); all 24 tests in `WardTests`; every rewritten test; the v0.42 schema change (additions only); D94, INT-59, INT-24, `PLAYER_API.md`.
- The ruling's test table, row by row: every row has a test that checks what the row says. "One spell, two warded permanents" uses an ability with two targets; accepted, because the only spells with several targets take creatures you control. Modes brings such a spell, and its walkthrough now has the row.
- Esper Sentinel's file against its Oracle text and its three Wizards rulings (2021-06-18).
- **The points the report raised:**
  1. *Players leaving:* played here at a fifth point, while the payer picks which floating mana to use, and with a payment source that leaves with its owner. Right each time.
  2. *New branch in `ResolveSpellTail`:* right, and needed (finding 1).
  3. *Shared payment tail:* Dawn of Hope and Ancestral Katana keep their behaviour; the only new thing for them is that a player who left pays nothing more.
  4. *Ward read once the spell is cast:* as the walkthrough decided, declared in D94.
  5. *New state* (`SpellIdsCastThisTurn`): written only by `SpellCastEvent` and the start of a turn; an Adventure counts as what was cast.
  6. *Tests run in parts:* no matter; CI ran everything on the head.
- **DSL v0.42:** adding to it was right. Only a version handed to the compiler is frozen (engine `HANDOFF.md`); the compiler pins v0.41.
- Played here as well: a printed ward with Regalia and Thorin's grant (three triggers, {2}, {1}, {2}); ward lost and granted again later (only the later one); two Sentinels, one paid (one card).
- Faults put into the code: equal wards merged again: 1 test fails, as it should. The new branch taken out: **no test fails** (finding 1).
- **No card lost:** `check-card` 0.3.59 and 0.3.60 give the same verdict and reason for all cards of the four published decks.

## Findings, none blocking
| # | Finding | Supported card? | Goes to |
|---|---|---|---|
| 1 | No test pins the new branch in `ResolveSpellTail`. In the test for it the creature leaves together with the ward's controller, so the spell does nothing either way. With a **stolen** creature it shows: without the branch the creature dies to a spell that was countered. The code is right | none is wrong | the modes ruling; test ready in `notes/ward-review-probes.cs.txt` |
| 2 | A leave while the payer picks which mana to use has no test. Played: right | none is wrong | the same |
| 3 | `check-card` fails Thorin, Company's Leader when Magda is in the same file: its driver only makes blocked attacks, so nobody is dealt damage. Older than ward (0.3.58 too), and only the checker: alone, as the compiler checks it, the card passes | the card itself works | beside Shattered Angel in the convoke ruling |

## The report's Magic scenarios
All three are right.
1. Murder at a creature with Regalia and Power Suit, first ward paid, second declined: countered, and the {2} stays spent (701.6b; Plate Armor and Bronze Guardian rulings).
2. Swords at a creature with ward that goes back to hand in response: ward still asks (Bronze Guardian ruling 2021-04-16); unpaid, Swords is countered; paid, it has no legal target (608.2b).
3. Esper Sentinel dies with 2 power while its trigger waits: {2} is asked (ruling 2021-06-18).

## Generality
Ward is the general rule: any mana cost, any number of instances, spells, abilities, triggers and copies. `unless` is one runner with room for "unless its controller pays". Its loader pattern takes only "draw N"; the general form (any effect, `targetController`) is named in the ruling and waits for its cards.

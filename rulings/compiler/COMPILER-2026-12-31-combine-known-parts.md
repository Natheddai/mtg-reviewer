# Compiler ruling: join known triggers, costs and effects freely

Date: 2026-12-31 · **Builder model: Sonnet. Reviewer model: Sonnet.** One slice, one session. After `COMPILER-2026-12-31-groundwork.md`.
Advances: ROADMAP "Later" 1, group 1 of `notes/more-cards-ranking-2026-12-31.md`. No walkthrough. `CHECKLIST.md` applies.

**In plain terms:** the compiler reads "{2}, {T}:" and it reads "you gain 3 life", but not the two together, because it knows whole sentences. This slice lets it join any trigger or cost it knows with any effect it knows, when the engine allows that. About 500 cards. What could go wrong: a joined sentence that means something else than its parts, so unclear ones are refused and a random sample is read against the print. Nothing is needed from you.

**Hard limits (user, 2026-12-31):** no supported card is lost, games get no slower, bugs the user reports come first. **A wrong card is worse than a missing one** (C4).

## Goal
About 500 more cards from today's 4528, none lost. Expected names: `notes/more-cards-candidates-2026-12-31.tsv`, slice `combine`. The list comes from a crude reader: it is a way to find what was missed, not a target to force. Report how many of the 504 are supported and group the others by reason.

## How
- One reader takes an ability apart: trigger and "if" clause, or cost and activation limits, or a spell; then its effects in order. Each part goes to the reader that already knows it, whatever place it was written for.
- The joined ability is offered to `ManifestOracle`. What the manifest lacks is refused by its missing shape, never bent to fit (C2, C3). Count those per shape: they are the next engine slice's asks.
- It runs only where today's readers fail, so no supported card's data changes. `tools/compare_cards.py` (save a run on `main` first) shows no changed card among the supported.
- Effects keep the printed order (608.2c).
- Since the groundwork: open modules by `docs/CODE_MAP.md`. The reader is a new module with its line in that map (a test asks for it; the map may hold 4 KB). `pattern_table.py` is nearly at its 60 KB limit: put no rows there, a second table if any are needed.
- The text check must read every new card as `match`. Teach it the joined forms (`tools/render_*.py`) from the printed rules text, not from the compiler's code. The reviewed list doesn't grow by more than five cards.

## Refuse by name, or read exactly
| Text | Reading |
|---|---|
| "Boast —", "Exhaust —", "Forecast —" and any keyword before a dash | adds a rule (702.142a, 702.177a): refuse. Only the ability words listed in 207.2c and flavor words (207.2d) are dropped. Channel is an ability word, but its cost discards the card from hand: `zone: hand` or refuse |
| "it", "that creature", "its controller" | only when one object can be meant: the one target, the trigger's object, or the source ("it deals 1 damage"). Otherwise refuse |
| "another target creature" in a second effect | a second target, not the first: refuse unless the manifest has it |
| "you may A. If you do, B" / "you may A, then B" | `optional` covers only the "you may" part; B follows it only as printed |
| "When ..., if ..., ..." | a condition checked twice (603.4), never dropped |
| "target player or planeswalker" | both, by the manifest's `playerOrPlaneswalker`; "any target" is another word (115.4) |
| "you gain 2 life for each ...", "where X is ..." | an amount the manifest has, or refuse |
| "Activate only ...", "once each turn" | kept, or the card is refused |
| "your opponents control", "each opponent" | all opponents in a four-player game |

## Checked by
- **Tests:** each trigger, cost and effect family in at least two places it did not work before; each refusal above.
- **Play scripts:** at least 20 cards that cover the trigger, cost and spell places with damage, life, draw, pump, keyword, tap, counters and tokens, chosen for the risks above; and the six ready scripts in `notes/more-cards-scripts-2026-12-31.json`, added as they are. Each can fail (`--mutants`).
- **The reviewer** draws 50 of the new cards at random (`random.seed` = the pull request number, names sorted) and reads each against its printed text. One wrong card means: find the cause, count the cards that share it, fix or refuse them all. These 50 count toward the user's 100.
- `corpus-line` in CI has a 35-minute limit: report its time; if it passes 28 minutes, check several cards per checker start, with the same verdicts.

## Done when
The goal's numbers are in the report with the refusals per missing shape, the scripts pass, no supported card is lost or changed, and CI is green. Out of room: ship the places that are finished (triggers, then costs, then spells) and say what is left.

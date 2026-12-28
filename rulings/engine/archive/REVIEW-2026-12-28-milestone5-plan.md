# Review: mtg-reviewer PR 187, milestone 5 plan and first rulings (head `f68abf3`, merged `ed7b2e6`)

**Verdict: approve.** Reviewer model: Sonnet.

Checked
- Roadmap: advances milestone 5 (may start, user 2026-12-28); playtest wishes stay first in line.
- Heads in the status match each repo's `main` (engine `563cf1b`, compiler `a150d6c`, play `bebff3e`); state budget 0 problems; `state-budget` green on the head, no new warnings.
- `relay/engine-player-0.3.84/` is identical to the engine's `dist/` folder (`SOURCE.txt` added), sums OK; decks `af253b9` equal Play's.
- CR 106.6 and 601.2g (`docs/cr/MagicCompRules_20261106.txt`) support the engine ruling.
- Code: `PlanSources` skips restricted and mixed mana; the Dragon, dimmed-spell and empty-search Known problems are in `app.js`; no card in the four decks discounts a spell by its target.

Amended after the merge, before any builder started: Fíli and Kíli also pays for Equipment and Saga spells; CR 109.2 cited; the Crucible made optional (its X and colour mix may not fit a Sonnet slice without a new question while paying), with the Play line to match.

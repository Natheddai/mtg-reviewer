# Review: Play PR 37, type picker, land colours, cost corner, price notes, block prompt (0.16.0)

Date: 2027-01-01 · Head `4309d04` (code `e8ed827`) · Ruling: the user's messages in the project thread · Reviewer: Sonnet.
**Verdict: approved.**

## Checked
- Source diff read (page, server view, tests, verify script, SCREEN.md); `engine/` and `decks/` untouched.
- The shortfall is the engine's: in 0.3.89 no seat view, `CardView` or `AvailableAction` carries a total and `Costs` is internal, so pointing at a card can only show the printed cost. The user allowed for this; the ask is `notes/engine-ask-price-facts.md`.
- Type picker: counts only the seat's own decklist and public boards (P2). None of the four decks' type cards aims at opponents, so that ranking is untried on a real card.
- `tools/verify/screen.mjs` (Linux): 0 faults; the land and picker screenshots looked at. Ablation: without the changeling filter the "type picker" test fails. "land look" and "screen C" tests pass.
- CI: 51 of 51 checks green on `4309d04`, no new warnings; merged as `3cddbf6`.

## Not blocking
1. Paying for a commander or an exiled card still says "for it" with no printed cost: the page sends the card only for casts from hand. Older than this slice for the name; commander tax is the commonest price change. Fix in the next Play slice.
2. A price part-way through paying is what is left to pay, so "(printed …)" can show beside a partial amount.

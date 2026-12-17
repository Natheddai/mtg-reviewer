# Compiler review: card batch 3, compiler half (PR 13, head b447396)

Reviewer: Sonnet-level review (START §10.1); this thread ran on Opus. Builder ran on Opus, not the ruling's Sonnet (the report says so); no effect on the verdict.

## Verdict
**Approved. Merged as a merge commit by the reviewer.**

## Checked
- Commits: 0a23f4e (both rulings, byte-equal to mtg-reviewer main), ad6af1a (credit rules §1 and §3), 30d6356 (HANDOFF trim), b37d3fc (re-pin 0.3.38), 5ed55b0 (patterns P078–P086), b447396 (report + HANDOFF).
- CI on b447396, push and pull request: test (3.10), test (3.13), corpus-line, lint all success.
- Trim 30d6356 touches only HANDOFF.md and docs/archive/handoff-archive.md; every removed line is kept (the three section headings come back with budget markers). tools/state-budget/state_budget.py is byte-equal to the relay copy. Size check on the head: HANDOFF.md 6753/10000, 0 problems.
- Re-pin: VENDORED-engine-0.3.38.sha256 lists 106 files; all match locally and all hashes are in the SHA256SUMS of relay engine-contract-0.3.38 and engine-checkcard-0.3.38.
- Deck files: SHA-256 of the four decks equal the report's.
- Spot check against Oracle text: Sunbillow Verge (second ability carries activateIf controls Mountain or Plains), Masterwork of Ingenuity (optional enter-as-copy of any Equipment), Path of Mettle // Metzali (ETB damage to each creature without the four keywords; attack-with-at-least-two transform; back face's three abilities including the random destroy of a creature that attacked this turn). All correct.
- Report: 15 of 16 batch 3 cards supported; Lorehold Archivist refused by name (prepare, batch 5). Corpus 2675 -> 2899 of 32502. Decks: Dain 32 -> 40/79, Frodo 32 -> 33/76, Slow Samurai 25 -> 27/73, Vrondiss 26 -> 30/77. No deck card lost support. Chromatic Star now passes.

## The ruling question
The ruling told you to copy the engine's `b3-card-*.json` shape files from the relay. They are in the engine repo, not in the relay; that was my error. Writing the tests from COMPILER_README "Engine 0.3.38" and Oracle text is accepted. No change asked.

## Engine findings (carried to the engine, not compiler defects)
1. Mox Jasper: the checker's smoke run reports "activation condition not met (602.5)" as a failure for a card whose activateIf is false in the smoke position. The checker should count an unmet activation condition as not-applicable, not fail.
2. Sun-Spider, Nimble Webber: the extra main phase shows as `GoToMainFor(0): ended at turn 36 step Draw pending`. Needs an engine look at how the checker drives an extra-phase card.
Both go into the next engine ruling after the combat preview; neither blocks this merge, since the compiler output matches the contract.

## Relay
Deck files relayed as `relay/compiler-decks-<merge sha>/` (byte-for-byte, SHA256SUMS, SOURCE.txt). Play takes them when a ruling names the folder (START §10.4).

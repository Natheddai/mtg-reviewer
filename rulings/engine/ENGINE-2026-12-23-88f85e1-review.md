# Review — E8b (engine PR 32, head `88f85e1`): approved

Date: 2026-12-23 · Reviewer: Opus, five sessions (split under the 150k cap). Merged as `7e0817f`; CI: all six checks green on `88f85e1`; the two `test` runs took 67 and 87 minutes (limit 120).
Ruling: `ENGINE-2026-12-23-e8b-library-payment-colour.md`. Engine 0.3.56, DSL v0.39, D90, PlayerApi 1.12.0. All nine cards built.

**In plain terms:** the engine can now play nine more deck cards (Dáin's Company, Herald's Horn, Gathering Stone, Dawn of Hope, Ancestral Katana, Brave the Elements, Feat of Resistance, Brainstone, Orcrist). They count in the deck lines once the compiler half (C8e) lands.

## Holds up
- Look at the top cards: only the looker sees them; only a taken card is revealed; a short or empty library works (701.20a, 701.20e, 609.3). A test finds another seat's view the same with the hidden cards permuted.
- Pay on resolution: not offered when unaffordable (118.3, 118.12); "if you do" and "when you do" read the payment made. "When you do" is reflexive, so Bifur doesn't double it (603.2d, 603.12).
- Colour or type chosen on resolution (608.2d); Brave's group is locked (611.2c); your own Equipment of the chosen colour falls off (702.16, 704.5n).
- Brainstone's order is yours (401.4). One life-gain event per lifelink source (119.9, 702.15e).
- E8a merge `bdacd30`: the six listed fixes match git's own re-merge; no test was lost.
- Findings 1, 2 and 5 of `ENGINE-2026-12-23-b87e790-review.md` are done.
- `capabilities.json` is byte-equal to what the engine prints. The full Orcrist passes `check-card`.

## Not checked
The card loader, `describe` and most test bodies were read, not run one by one; the full CI run covers the tests. PLAYER_API was not compared line by line with the code. The capabilities diff was only skimmed.

## Findings (none blocks; all to the next engine ruling unless marked)
1. A card that reads "the chosen type" with no entry choice loads. Run here: Herald's Horn without its choice passes `check-card`, and so does its cost reduction alone. In play it should match nothing (607.2d; read, not run). Refuse it by name.
2. `e8b-orcrist.json` is not the real card. Correct it: {3}, +2/+2 and trample, equip {3}.
3. No changeling in the engine (702.73a), so a look for a chosen type can't count one by that ability. Own slice, before changeling cards.
4. Missing tests: Herald's Horn with no type chosen; another seat's view during Brainstone's question; a creature turning white after Brave; Gathering Stone's upkeep trigger. The `Word` helper tries only "nonsense" as an illegal answer; also try a real word of the other kind.
5. Eight older cards never use their ability in the random games (named in the builder's report). Add decks for them.
6. The JSON schema accepts Brainstone at 0.38. The loader was not tried.
7. The mutation test skips most Herald's Horn and Gathering Stone mutants. A one-card look reads "from among them".

## For Play, at its next re-pin
- Answer `LibraryLookRequest` (asked even when nothing can be taken) and `ChooseWordRequest` (can't be declined).
- `ChooseObjectsRequest.Ordered`: the first chosen ends on top.
- Payments on resolution carry `SourceStackId` and can't be cancelled; `AbilityIndex` is then -1 on `AbilityManaPaymentRequest`, null on `ManaSourcesRequest`.
- **Never show a player the engine's raw log:** it holds looked-at cards.

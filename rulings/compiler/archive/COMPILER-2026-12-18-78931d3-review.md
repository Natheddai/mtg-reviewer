# Review: mtg-compiler PR 15, compiler 0.3.46 — card batch 5 (head `78931d3`)

Date: 2026-12-18. **Verdict: approved; merged by the reviewer as `20000a5`** (merge commit, head-SHA guarded).

**In plain terms:** all 10 batch-5 cards (the 7 new ones plus Torbran, Dragonborn Champion and Opal-Eye) compile and pass the engine 0.3.46 checker. Decks went up (Dain 45, Frodo 42, Slow Samurai 34, Vrondiss 36). Not everything is clean: Swords to Plowshares is only the Exile half of its family, 20 planeswalker-condition cards are stuck on an engine gap, and one card (Old Gnawbone) still fails the checker.

## Evidence
- CI on `78931d3` (both the push and pull_request runs): `lint`, `test (3.10)`, `test (3.13)`, `corpus-line` success.
- Ruling `rulings/COMPILER-2026-12-18-batch5.md` is byte-equal to the one in `mtg-reviewer` (diffed). Vendored `tools/engine-checkcard/MtgEngine.dll` matches `relay/engine-checkcard-0.3.46/` and its `SHA256SUMS` check out. `ENGINE_VERSION` 0.3.46.
- The four deck files in `output/decks/` hash to the SHA-256s the report lists.
- Lines (the report's, CI regenerates and byte-checks the corpus line): corpus 2962 → 2998 of 32502; precon 106 → 110; own 129 → 139. Decks Dain 43 → 45/79, Frodo 40 → 42/76, Slow Samurai 31 → 34/73, Vrondiss 32 → 36/77. No deck card went down.
- I did not re-run the suite locally; CI is the evidence.

## Judged
- **Swords to Plowshares (CR 701.8a, 608.2h):** Exile target creature, its controller gains life equal to its power, read with the power as the creature last had it on the battlefield. The report's "Exile + `gainLife` by `statOf` power" is the right reading. The "Destroy first" lists failing the checker is an engine finding, relayed in `notes/engine-asks-batch5.md`.
- **Self-or-another marker (Scourge of Valkas, Dragon Tempest):** the card's own types decide, a non-matching card is refused (C4). Accepted.
- **Oracle deviation:** the C# `ManifestOracle` effect-list fallback lacks the DeclaredSequence exemption; the Python port keeps it, pinned by a test. Accepted as declared; relayed to the engine.
- **Planeswalker conditions:** 20 cards compile and are rejected by the checker because `cardTypes` has no Planeswalker. They stay residue (C4). Relayed.

## Findings accepted
All eight declared items of the report; none hides a failure. The one checker-fail left is Old Gnawbone (watcher `dealsDamage`, "a creature you control deals combat damage to a player", `that many`): same engine fault as the old Dragonborn Champion.

## Next
`COMPILER-2026-12-18-card-status-list.md` (C6, Sonnet): the per-card pass/fail list. Engine asks: `notes/engine-asks-batch5.md`.

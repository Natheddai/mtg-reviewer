# Review: mtg-engine PR 17, 0.3.42, card batch 4 (build)

Date: 2026-12-18 · Ruling `ENGINE-2026-12-17-batch4.md`; walkthrough go-ahead `ENGINE-2026-12-17-dc162a4-walkthrough-review.md`.
**Verdict: approved, merged** as `af50d1e` (merge commit; tree equal to the reviewed head `0585d5a`).

## Evidence
- CI on `0585d5a`: test, dist-check and lint all success (push and pull_request runs).
- Report `reports/2026-12-18-45d2b14.md`: gate 1 1175/1175 and the 1000-game fuzz pass; gate 2 builds; contract fresh; dist ALL MATCH.
- Fuzz: new digest `BE910E69…6DF0`; the `restore-0.3.41` run gives `89448FCE…3C81`, equal to 0.3.41's digest in `reports/2026-12-17-149fd45.md`.
- `45d2b14` changes only `dist/` against `72fee6c`.

## Checked
- The seven changes of the walkthrough review: each is named in the report with its test or entry (vigilance pays, cast copies count, Opal-Eye's left-out sources with a test, INT-37 to INT-45 with Scryfall URLs and dates, the Phyrexian default in D77, the restore switch, Play's new requests).
- 616.1 both orders: eight `Test_B4_Pair_*` tests cover Torbran with a shield, protection and a redirect, and a redirect with a shield including the 616.2 re-ask. I read the Torbran-shield, Torbran-redirect and redirect-shield expectations against 615.7, 614.5 and 616.2: they are right.
- Opal-Eye's Oracle text (relay oracle) is "would deal damage this turn", with no "to you", so the redirect catching damage to an opponent is correct.
- Per-commit ablations listed for every build commit. Own bugs reported and fixed (golden replay, Genji Glove manifest, Phyrexian shortcut).
- Schema v0.27 to v0.28: additions only, versionOk; PlayerApi 1.6.0; capabilities additions only.

## Carried
- Norn's Annex's ruling page could not be re-fetched on 2026-12-18 (INT-40 says so): re-check at the next batch that touches Phyrexian mana.
- The checker has no live check for Reliquary Tower (deviation): fine for now.
- Next: C4 (`COMPILER-2026-12-18-batch4.md`) and W1 beside it. Relay folders `relay/engine-contract-0.3.42/` and `relay/engine-checkcard-0.3.42/` added from `af50d1e`.

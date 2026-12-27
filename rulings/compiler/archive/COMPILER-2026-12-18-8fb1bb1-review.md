# Review: mtg-compiler PR 14, compiler 0.3.42 — card batch 4 (head `8fb1bb1`)

Date: 2026-12-18. **Verdict: approved; merged by the reviewer as `1f40293`** (merge commit, head-SHA guarded).

**In plain terms:** 14 of the 17 batch-4 cards now compile and pass the engine's checker. The other three are held back for engine reasons, not compiler ones, and E5 fixes all three on the engine side; C5 then picks them up.

## Evidence
- CI on `8fb1bb1`: `test (3.10)`, `test (3.13)`, `corpus-line`, `lint` success (push and pull_request runs).
- Re-pin: `ENGINE_VERSION` 0.3.42, DSL 0.28; `tools/state-budget/` byte-equal to `relay/state-budget/` (SHA256SUMS and script checked).
- Lines: corpus 2899 → 2962; decks Dain 43/79, Frodo 40/76, Slow Samurai 31/73, Vrondiss 32/77; no deck card went down. `vrondiss.json` SHA-256 matches the report.
- Mox Jasper and Sun-Spider (PR 13 findings) pass the 0.3.42 checker.
- The Reaver Cleaver (E5) and Lorehold Archivist (E8) refused by name, as ruled.

## The three held-back cards (judged against engine `238e278`)
| card | why held back | engine bug? | fixed in | compiled in |
|---|---|---|---|---|
| Torbran, Thane of Red Fell | "a red source": the manifest's `amountSource.fields` is `controller`, `of` only (`DslV06Tables.cs` `AmountSourceFields`), so the compiler can't say "red" | yes, contract gap (the manifest must list what the engine reads, I12) | E5 ride-along | C5 |
| Dragonborn Champion | checker: watcher `DealsDamage` with `amountAtLeast 5` never placed; the probe's grizzly deals 2. E4's in-game tests (`Test_B4_Dragonborn_*`) pass, so the game is right | yes, checker probe | E5 ride-along | C5 |
| Opal-Eye, Konda's Yojimbo | checker: the bushido probe tries to attack with a defender creature ("game over before declarations"); either keyword alone passes | yes, checker probe | E5 ride-along | C5 |

## Findings accepted
- `addDamage` has no smoke probe; the C# `ManifestOracle` doesn't read `manaPatternPhyrexian` (the Python port does). Both added to E5's ride-along.
- "Creatures can't attack you or planeswalkers you control" read as `defender: you` until the manifest has planeswalkers (E8): accepted; E8's compiler half revisits Ghostly Prison and Norn's Annex.
- `{C/P}` not read: correct, the manifest pattern is `[WUBRG]/P`.

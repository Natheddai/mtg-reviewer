# Compiler ruling — 4f99abb..a81c4fc (Equipment + Sol Ring) → blocker triage, then the compiler-only gaps

Reviewer model: Claude Opus 5.5 · Date: 2026-11-27 · **Builder model: Sonnet.**

**In plain terms:** Equipment worked: the decks went from 5/0/3 to **Dain 7/79, Frodo 7/76, Vrondiss 5/77**, each card confirmed by the engine's own checker. The remaining blockers are of two kinds. Some are sentences the engine can already run but the compiler can't read yet; those are cheap, compiler-only work. Others need new engine features. This slice sorts every remaining deck sentence into those two piles, then teaches the compiler the biggest compiler-only ones, choosing those that unlock whole cards. The engine pile tells the reviewer what to ask the engine for next. It costs one Sonnet session. Nothing is needed from the user except the scenario check.

## Verdict on a81c4fc
**Approved.** CI green on `bd7a5ec` and `a81c4fc` (both test runs, `lint`). Ruling verbatim. The deck numbers match the reviewer's own read of `deck-report.json` (7: Aerial Responder, Basilisk Collar, Command Tower, Plateau, Radiant Summit, Sword of Vengeance, Twinscroll Shaman; 7: Basilisk Collar, Darksteel Plate, Fireshrieker, Loxodon Warhammer, Swiftfoot Boots, Sword of Vengeance, Vulshok Morningstar; 5: Arcane Signet, Cinder Glade, Command Tower, Sol Ring, Swiftfoot Boots). The ablation is real. Keeping an ungrantable keyword from partly compiling (C4) is exactly right. The `_v06ify_targets` fix was a good find.
- **Kor Halberd (O-9):** an engine checker bug, confirmed. It goes to the engine as G2. The named `KNOWN_ENGINE_DISAGREEMENTS` entry is accepted. **Delete it in the re-pin that vendors the fixed checker,** and show Kor Halberd passing.

**Findings:**
1. **Deck membership in the table is wrong again.** Swiftfoot Boots is listed under dain, but `data/decks/dain.txt` doesn't contain it, and `deck-report.json` doesn't count it there. Take deck columns from `deck-report.json`, the same way as oracle text: never write them by hand.
2. **Three red pushes.** `738936e` and `c10812a` were the declared checker case. **`27532e1` was not:** it was the C5 byte-stability step failing on `precon`/`templates-combined.md`, which needs no .NET. Before every push, run the full CI sequence locally except the checker step. The only acceptable red push is the declared checker-only one.
3. **The top-5 table changed meaning.** The ruling asked for the deck cards' residue phrases. The report gave own-corpus blocker categories (`unmatched_text` 156), which can't aim a slice. The triage below replaces it.

## This slice
1. **Triage tool + report.** For every residue sentence of every deck card that isn't fully supported (`deck-report.json`), group by normalized phrase. For each group give:
   - its count, and the cards it blocks;
   - **"compiler-only"** if the 0.3.11 manifest already declares a shape that expresses it (name the manifest entry and the `COMPILER_README.md` section);
   - otherwise **"engine gap"**, with a proposed node shape (C2, same as `missing-nodes`).

   Write it to a byte-stable `output/v06/blocker-triage.md` (+ `.json`). Also list the **cards one compiler-only group away from fully supported**, and the cards one engine gap away.
2. **Recognisers for compiler-only gaps, chosen by whole cards unlocked,** not phrase count. Implement until **at least 5 more deck cards** compile with zero residue and pass the engine checker, or the compiler-only pile runs out (say which). Each pattern gets C8 negative cases. Only shapes the manifest declares (C7).
3. Regenerate the deck report; the CI checker run is the verdict, as before.
4. Commits: ruling verbatim, `compiler 0.3.11: blocker triage`, one commit per recogniser family, the deck-report reconcile if needed, then the report.

## Report
As before, plus: the deck line; every card that moved, with oracle text **and deck membership** from the data; ablation (loosen one new pattern so its negative case matches); CI link with a line per changed number; **the top 10 engine-gap groups, by cards unblocked** (the reviewer turns these into engine slices); and **Magic scenarios (2–3)** from the newly supported cards.

Push, CI green (both workflows), stop.

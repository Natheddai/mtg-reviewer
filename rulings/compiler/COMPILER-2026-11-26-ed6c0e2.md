# Compiler ruling — b15944c..ed6c0e2 (C8 negative cases) → re-pin to engine 0.3.10 + enters-tapped recognisers

Reviewer model: Claude Opus 5.5 · Date: 2026-11-26 · **Builder model: Sonnet.**

**In plain terms:** the engine can now run lands and creatures that enter tapped, enter untapped or enter with +1/+1 counters, including "enters tapped unless you control…". This slice points the compiler at that engine release and teaches it to read those sentences, so cards like Cinder Glade become playable. It is the first slice in a week that should move the deck numbers. It costs one Sonnet session. What could go wrong is a land whose "unless" wording is close to a supported one but means something else (for example a shockland's "you may pay 2 life") being read as supported; the negative tests and the Magic scenarios are how that's caught. Nothing is needed from the user except the scenario check.

## Verdict on ed6c0e2
**Approved.** CI green on `ed6c0e2` (`test (3.10)`, `test (3.13)`, `lint`); ruling verbatim; `output/` unchanged; 1089 → 1123. All 28 patterns have a real near miss, the allowlist is gone, and both ablations hit the specific case. The HANDOFF refresh commit (`029b2fa`) was right to make.

## This slice
1. **Re-pin.** Source: `Natheddai/mtg-reviewer` `relay/engine-contract-0.3.10/` (engine `89afa3e`; check `SHA256SUMS` before vendoring). Vendor only what code or tests read, each file unchanged: `capabilities-0.3.10.json`, `card-dsl.v0.11.json`, `schema-diff-v010-v011.json`, `COMPILER_README.md`, and the restamped `examples-v06/` with their `expected.json` if your tests read it. Bump `ENGINE_VERSION`, update the `--capabilities` file in `ci.yml` in the same commit. The v0.6-style path (intake, oracle corpus, ranking) moves to v0.11: its default schema and its stamp follow the loaded schema (C6). The live v0.5 path is unchanged.
2. **Coverage delta first, recognisers second:** commit the re-pin alone, regenerate `output/`, and report before → after per status. The re-pin by itself should change no card's status; if one moves, explain it.
3. **Recognisers** (the C1 shapes, exactly as `COMPILER_README.md` gives them; the manifest key `entryReplacements` is the capability C7 requires):
   - "This land enters tapped." / "~ enters tapped." → self `enterTapped`.
   - Battle lands: "…enters tapped unless you control two or more basic lands." → `unless` `controls` with supertype Basic, `atLeast` 2 (INT-6).
   - Checklands: "…enters tapped unless you control a Mountain or a Forest." → `unless` `any` of two `controls` with subtypes.
   - Fastlands: "…enters tapped unless you control two or fewer other lands." → `unless` `not` `controls` other lands `atLeast` 3.
   - "~ enters with N +1/+1 counters on it." (fixed N ≥ 1) → self `enterWithCounters`.
   - Only the shapes the manifest declares. Everything else stays `unparseable` with its phrase in missing-nodes, e.g. a shockland's "As ~ enters, you may pay 2 life. If you don't, it enters tapped." (optional cost, not shipped), "unless it's your first, second, or third turn", "enters with X +1/+1 counters", "enters with a … counter" of another kind, or an "unless" naming an opponent.
4. **C8:** each new pattern gets negative cases in `NEGATIVE_CASES`: at least the shockland sentence, an X-counters sentence and a different counter kind. C8's narrowest-match rule applies: "two or more basic lands" must not accept "two or more lands".
5. **Goldens:** one real card per recogniser (e.g. Cinder Glade, a checkland, a fastland, and a creature that enters with counters; prefer cards from the three decks), each passing `check-card` against the 0.3.10 manifest.
6. Re-run `python tools/unlock_ranking.py --capabilities capabilities-0.3.10.json` and regenerate `output/v06/unlock-ranking.md`.
7. HANDOFF: the engine pin, the v0.11 stamp, close O-1 (re-opens with the next engine contract).

Commits: ruling verbatim, then `compiler 0.3.10: re-pin to engine 0.3.10 (DSL v0.11)`, then `compiler 0.3.10: enters-tapped / with-counters recognisers`, then the report.

## Report
Per-commit table; the coverage delta for each of the two code commits; every card that changed status and why; ablations (loosen one new pattern so its negative case matches, shown failing); CI link with a line per changed number; and:
- `Decks (distinct non-basic cards fully supported): Dain a/79, Frodo b/76, Vrondiss c/77 (was 4/79, 7/76, 3/77)`, plus the cards that moved, by deck;
- **Magic scenarios to check (2–3):** real cards from the decks, e.g. "Cinder Glade: compiled as 'enters tapped unless you control two or more basic lands'; engine verdict supported".

Push, CI green (both workflows), stop.

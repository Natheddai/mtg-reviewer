# Review: compiler PR 23, C8e re-pin to engine 0.3.56 (head `d1d23a8`)
Reviewer: Sonnet. Verdict: **approved**. CI on the head: test 3.10/3.13, corpus-line, lint all success. Merged `3d85202`.
- Checked: the diff (`batch12.py`, the oracle port); vendored `.dll`s and manifest match the relay; `test_batch12.py` 24/24 with the engine checker; two ablations fail as they should (chosen-type guard, payment pattern).
- The nine ruled cards and the other 91 new ones read against Oracle text (keyword lines and unchanged abilities not all reread): none wrong. None lost.
- Numbers: decks **Dain 59→61/79, Frodo 60→62/76, Samurai 46→51/73, Vrondiss 52→53/77** (pass bar met). Corpus **4144→4244**/32502, precon 154/652, own 205/280.
- Generality: each shape is a general reader over manifest rows; no per-card code.

## Findings, none blocking (to C9)
1. The compiler's `CLAUDE.md` still says CI runs on every push and a PR head has two runs (checklist step 4, Commands). CI now runs on pull requests and `main` only. Fix with the plugin fallback lines.
2. "Whenever this creature or another Zombie you control dies" (Archghoul of Thraben) is read as "a Zombie you control dies": differs only if it stops being a Zombie. Same family as O-31.
3. The chosen-type guard skips two-faced and adventure cards; the five pool cards there that read it are all unsupported today.
4. Gathering Stone's "enters and at the beginning of your upkeep" is written as two triggered abilities; same result in play.

## Engine asks (relay)
O-31: `selfOrAnother` for `dies` triggers and keyword/stat/`anySubtypes` filters; the checker can't drive `anyOf` for Loran; the checker passes "the chosen type" with no choice on entry.

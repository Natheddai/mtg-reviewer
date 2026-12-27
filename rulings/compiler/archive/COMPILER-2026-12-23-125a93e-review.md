# Review: compiler PR 22, C8d re-pin to engine 0.3.55 (head `125a93e`)
Reviewer: Sonnet. Full review of `eeb2713` in two parts (`notes/c8d-review-partial.md`), then a fresh re-review of the fix only. Verdict: **approved**. CI on the head: test 3.10/3.13, corpus-line, lint all success (push and pull_request runs). Merged `50d1d37`, 18:28 UTC.
- Full review: the 32 newly supported cards read against Oracle text; one wrong (Fíli the Pathfinder lost "Fíli or", CR 201.5, 603.6a).
- Fix (`eeb2713..125a93e`): now `anyOf: [{self}, another nontoken <noun> you control]`. Recompiling the 257 oracle entries with " or another " in their text at both commits, two outputs differ: Fíli and Arahbo, the First Fang. Both match their Oracle text.
- Bifur's shared change (15 cards) and Koll's "if it was enchanted or equipped" (CR 603.4, 603.10a, 608.2h): checked in the partial review, not blocking.
- O-31 gap accepted as a follow-up: Loran, Disciple of History still misses a nonlegendary copy of itself. It is the older behaviour, needs a copy that is not legendary, and the checker can't drive the `anyOf` shape for it. Carried to C8e section 5.
- Numbers: decks **Dain 52→59/79, Frodo 59→60/76, Samurai 46/73, Vrondiss 51→52/77**. Corpus **4112→4144**/32502 (32 gained, 0 lost); precon 150/652, own 196/280 as reported.
- Published: `relay/compiler-decks-125a93e/`, `relay/compiler-card-status-125a93e/`.

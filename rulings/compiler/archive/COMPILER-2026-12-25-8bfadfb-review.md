# Review: compiler PR 28, C13 on engine 0.3.69 and DSL v0.45 (head `8bfadfb`)
Reviewer: Sonnet. Verdict: **approved**. CI on the head: test 3.10/3.13, corpus-line, lint all success (this replaces the builder's full local run, which had 3 failures of 3,000; they were fixed and only the affected files re-run).

Numbers: decks **Dain 70→71/79, Frodo 73/76, Samurai 64→66/73, Vrondiss 67→69/77** (279/305). Corpus **4443→4451**/32502, precon 165→167, own 250→255/280. No supported card lost.

## Checked
- The five compiled cards read against their text: Klauth, Crucible of the Spirit Dragon, Konda's Banner, Depala, Banner of Kinship: none wrong.
- Their scripts pass. 13 of 15 single-detail changes to the card JSON made a script fail (the two others are below).
- card-status.tsv against `main`: only gains. No test weakened (version restamps; one refused charge-counter case now read).
- Mystic Forge and token copies left out, as told.

## The 0.3.69 pin
The builder's re-pin (00:33 UTC) came before 0.3.70 was relayed, so the ruling allows it. v0.45 in `0.3.70/` only adds to the copy the compiler vendors. Its frozen form is the `0.3.70/` one; the engine's next new vocabulary goes into v0.46. The next compiler slice pins `0.3.70/` and takes Helm of the Host and Cadric. The builder's HANDOFF line "C13 freezes it" means this pin.

## Findings, none blocking (for the next compiler ruling)
1. Konda's Banner: limiting the creature-type bonus to "you control" still passes; no script has an opposing creature sharing a type.
2. Depala: changing "Depala becomes tapped" to any creature of yours still passes; no script taps another creature.

No Magic reading without an official ruling.

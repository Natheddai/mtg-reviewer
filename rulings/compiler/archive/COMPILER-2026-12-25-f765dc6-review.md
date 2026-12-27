# Review: compiler PR 29, C14a on engine 0.3.76 and DSL v0.46 (head `f765dc6`)
Reviewer: Sonnet. Verdict: **approved**. CI on the head: test 3.10/3.13, corpus-line, lint all success (this replaces the builder's full run, which had 8 failures; they were fixed and only the affected files re-run).

Numbers: decks **Dain 71→76/79, Frodo 73→74/76, Samurai 66→67/73, Vrondiss 69→71/77** (288/305, as the ruling expected). Corpus **4451→4478**/32502, precon 167→169, own 255→263/280. No supported card lost. The 19 extra cards are changelings.

## Checked
- The eight compiled cards, the four attack-tax cards and the 19 changelings read against their text: none wrong.
- Scripts of the eight, Konda's Banner and Depala pass. 24 of 25 single-detail changes to the card JSON made a script fail (the other is below). After Rhythm of the Wild is destroyed, a new creature gets no riot.
- First-name reading (CR 201.5c, "a shortened version of its name"): **accepted**. It is limited to a two-word legendary name as the subject of its own trigger.
- Konda's Banner: **the builder is right and the ruling's wording was wrong.** The text has no "you control", so an opposing creature of a shared type does get the bonus; the script expects it and fails if the card is narrowed.
- Tests changed only for the pin, the newly supported cards and the 201.5c reading; the three text-check exemptions for planeswalkers are gone.

## Findings, none blocking (C14b or the next compiler ruling)
1. Helm of the Host: removing "on your turn" still passes; no script has it equipped during an opponent's combat.

No Magic reading without an official ruling.

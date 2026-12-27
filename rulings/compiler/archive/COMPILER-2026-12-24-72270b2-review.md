# Review: compiler PR 26, C11 re-pin to engine 0.3.65 and seventeen deck cards (head `72270b2`)
Reviewer: Sonnet. Verdict: **approved**. CI on the head: test 3.10/3.13, corpus-line, lint all success. Merged `8834aa6`.

Numbers: decks **Dain 69→70/79, Frodo 65→70/76, Samurai 59→61/73, Vrondiss 57→66/77** (267 of 305, pass bar met). Corpus **4290→4383**/32502, precon 157→163/652, own 228→245/280.

## Checked
- Card status before and after: none lost; 93 gained, the seventeen deck cards among them.
- New readers (`choices`, `x_costs`, `exile_play`, `auras`, the `batch5` Balin change) read in full; the `oracle_v06` port not line by line.
- Balin compiles to "itself or another Dwarf" (603.2). The narrower rule (card-type nouns and targeted triggers keep one selector) is declared under O-31.
- Card scripts read against card text; I broke compiled cards by hand (duration, "you control", "an opponent controls") and ran the scripts.

## Found in review, fixed before merge
1. `auras.py` read "+1/+0 for each ..." as +1/+1. No card in the pool has that wording with these two types today. Test added.
2. Outpost Siege's "that turn only" check could not fail (it ran on the opponent's turn).
3. Dragonhawk's "until your next end step" and "you control", and Ossification's "an opponent controls", were not checked.
4. The engine ask named `destroy` only; exile is blocked too.

## Engine ask (O-34), for Duet
See `notes/engine-asks-batch7.md`, "From the C11 review".

## Readings for the user
None.

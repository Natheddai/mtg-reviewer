# Review: identical tokens as one group, ruling and walkthrough (PR 196)

Verdict: approve with changes. Head `b73c36d`. Documents only; the changes are in the two files, marked (R) in the walkthrough. Engine read and run at `4b4405e` (0.3.85), rules text as the walkthrough names it. Merging is the go-ahead for the build, after the numbers slice and player-facing facts.

## Against the user's limits
- **No token limit; same results as separate tokens:** the design meets both. Every token stays its own object, no event, state or log changes, and a wrong grouping can only come from a fact missing from the comparison.
- **A token that differs leaves:** tapped, counters, attached, damaged, just arrived and targeted all split, by a stored field or by "alone".
- **1,000 with no noticeable waiting, 3,000 playable:** not met as written for two ordinary boards (F1, F2). Changed.

## Findings, all fixed in the documents
- **F1, a team pump.** A token in the affected set of an effect from a resolution was alone, so one "creatures you control get +1/+1 until end of turn" broke up the whole crowd. Measured on the trial: the attack with 1,000 goes from 0.06 s to 0.5 to 1 s, with 3,000 to over 3 s (targets 0.1 and 0.5 s). None of the ruling's boards showed it. Now tokens under the same such effects stay together, and it is a board of its own.
- **F2, tokens with a constant ability of their own** (a Construct) had no target, and leaving them out was a permitted cut that nobody would have seen as a missed goal. Trial: 1,000 attack in 1.3 s; 3,000 have steps of 6 s. Now a board with targets and a sound way to group them; a cut leaves the goal open.
- **F3, facts missing from the comparison:** who had first strike as the first damage step began (510.4, read by `DealsThisStep`), a planeswalker being attacked, a replacement effect's source or redirect target (609.7a, 614.9). A test now lists every object id in the state, so later slices can't add one unseen.
- **F4, checked mode could compare a wrong answer with itself,** if a member's own answer used the same new lists. It now uses the old code path, and covers every answer a converted loop takes.
- **F5, the preview has a second budget,** 2,000 decisions: about 500 attackers with attack triggers reach it. Kept on purpose, now said plainly: it makes a preview incomplete, it limits no game.
- **F6, the permitted cut "grouping blockers"** could be read as dropping the part without which 1,000 against 1,000 never ends. Now worded.
- **F7, the CI count** counted layer answers, but the main cost today is a search inside each answer. It now counts permanents looked at too.

## The author's three weak spots
- Own constant effects: F2. Tokens that each pump all the others stay slow (1,000: 3 to 5 s a pass); the ruling now says so in its first paragraph, and it is measured, not targeted.
- The event budget: grows with the board, which settles it for plain attackers; F5 for the rest.
- The block question: the engine's share is fine (3,000 against 3,000, all blocking, 2.9 s at worst in the trial). Its size matters when Play sends it to the page; the ruling hands that to Builder.

## After the numbers slice
It fits: sums go through that slice's module token by token. The walkthrough now has a recheck list for it and for the facts slice, whose new view part is one more loop over every token.

## Not checked
- The author's log comparison and test run (taken as reported).
- F1's and F2's new grouping has not been tried in code; checked mode and the logs are the proof.

# Review: engine PR 47, token copies (head `9e79fed`)

**Verdict: approved and merged** (`19fd231`), after one fix to a test (R1). Date: 2026-12-25. Reviewer: Opus, one fresh session (Duet), which did not build it. Ruling: `ENGINE-2026-12-24-token-copies.md`. Engine 0.3.70, DSL v0.45 (still open, additions only), D104, O-73 new, PlayerApi stays 1.25.0.
CI, all jobs green on the head, the 1,000 random games included: 1,791 tests, https://github.com/Natheddai/mtg-engine/actions/runs/51698815309. The first head, `b036efa`, was red in its last job (R1); the review read that head, and the new one differs from it in one line of `FuzzTests.cs`.

**In plain terms:** Helm of the Host (Dain, Frodo) and Cadric, Soul Kindler (Dain) play by the rules. No fault found that a player would meet.

## Checked
- The whole `src/MtgEngine` diff against the ruling, the CR and all fifteen Wizards rulings on the two cards; the new and changed tests; D104. Both card files against the stored card texts.
- **The shared token-copy code.** `MakeTokenCopy` appends the same events in the same order as the two places it replaces. The one added call, for the enduring story, does nothing inside myriad's group. Played: the logs of 122 test scenarios (copy spells, Clones, myriad, tokens that enter tapped; 15 of them make a token copy) are byte for byte those of 0.3.69, once the new last-known field is left out.
- **What the game remembers about a copy that has left.** That field is the only change in old logs: without it, games 200 to 229 (without the new cards) are byte for byte those of 0.3.69. It is needed: without it exactly two of the new tests fail, the two about a Clone that has gone.
- **No supported card lost.** All 4,443 cards that the compiler counts as supported (4,383 at the last review, 60 more since C12): 0.3.69 (stamped v0.44) against 0.3.70 (v0.44 and v0.45). No answer differs. One reason text does: Gimli of the Glittering Caves passes in both, and the check now really sets off his trigger. **Card texts:** none differs.
- **Speed.** Games 200 to 207, three times in turns: 21.7, 25.6 and 25.1 s against 25.0, 26.7 and 25.7 s of processor time. Games 200 to 229: 63.3 against 64.9 s. The differences are smaller than those between two runs of one build. CI's 1,000 games: 0.50 ms per action on the first head and 0.76 on the second, which has the same engine code (0.66 at 0.3.69); that is the difference between CI's machines.
- **Played besides the builder's tests, all right:**
  - Helm and its creature are destroyed **together** in response to the trigger: the token is made (Helm was still on it as it left), whichever of the two entered first.
  - Cadric copies Helm: both Helms make a token. A Clone of such a token isn't legendary, so Cadric doesn't trigger; Helm on that Clone makes another token that isn't legendary.

## The builder's reading: right
The creature leaves first, Helm after it, both before the trigger resolves: **no token.** 608.2h uses Helm as it last existed on the battlefield, and then it was on nothing. Wizards' ruling of 2018-04-27 says the same in two steps: the creature gone, no token; Helm gone, the creature it last equipped. The second step is about a Helm that leaves while it is on a creature.

## Findings
| # | Finding | Supported card? | Goes to |
|---|---|---|---|
| R1 | **Blocked the first head; fixed in `9e79fed`.** The random games must reach an activation that pauses while it pays its cost (two replacement effects to order, 616.1). Only one of the 1,000 games did, seed 135, and the new token-copy games took it over (`seed % 16 == 7`). Three tests with fixed positions still cover the rule and pass | none; a coverage gate | done: game 135 keeps its old cards. `notes/engine-slice-checklist.md` now asks a slice that takes over games to compare what they reached |
| R2 | The player interface doesn't say that a token isn't legendary: `PermanentView` has types and subtypes, but no supertypes. A page that shows the copied card's text still reads "Legendary" on Helm's token. The rules are right; only the display can mislead | Helm's tokens | the planeswalker slice, which adds fields to that view anyway: an optional field, "legendary as it is now" |

Limits as the builder says them, all allowed by the ruling: choices "as it enters" aren't asked for a token (O-47), a copy that would be an Aura isn't made. Nothing in the four decks that Helm or Cadric can copy needs either.

## The report's Magic scenarios
All three are right.

## For the compiler (Builder)
- **C13: pin 0.3.70, v0.45** (`relay/engine-contract-0.3.70/`, `relay/engine-checkcard-0.3.70/`), not 0.3.69. Pinning it freezes v0.45. Seven cards wait there: Klauth, Crucible of the Spirit Dragon, Depala, Konda's Banner, Banner of Kinship, **Helm of the Host, Cadric**.
- **If C13 has already started on 0.3.69,** change the pin before it merges: 0.3.70's v0.45 only adds to 0.3.69's, so nothing written for 0.3.69 has to change.
- The forms are in `COMPILER_README.md`, "Engine 0.3.70". Refused by name: any other exception, more than one token, a chosen target, keywords for a limited time.

## For Play
Nothing new to answer. Until R2 is built, a token's card text may say "Legendary" when the token isn't.

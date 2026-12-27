# Review: engine PR 45, left-over cards 2 (head `fa3fc83`)

**Verdict: approved and merged** (`344d179`). Date: 2026-12-24. Reviewer: Opus, one fresh session (Duet), which did not build it. Ruling: `ENGINE-2026-12-24-left-over-cards.md`, slice 2, with the {X} ruling and walkthrough it names. Engine 0.3.68, DSL v0.44 (still open: the compiler is on 0.3.65 and has no open branch or pull request), D102, O-71 new, A-4 closed, PlayerApi 1.24.0.
CI, all jobs green on the head, the 1,000 random games included: 1,741 tests, https://github.com/Natheddai/mtg-engine/actions/runs/51677243102.

**In plain terms:** when a player orders triggers or replacement effects, each one now says which card it is, what it does and what set it off. Klauth and Crucible of the Spirit Dragon (both Vrondiss) play by the rules. Konda's Banner didn't fit and is not started. Two labels are wrong or say too little (Path of Ancestry, Duergar Hedge-Mage); the game itself is right, and both are the first step of the next slice.

## Checked
- The whole `src/MtgEngine` diff against the ruling, the walkthrough and the CR; the new tests; the changed old tests (nine name the engine version, one the PlayerApi version, one counts selector positions); D102. Both card files against the stored card texts, and all five Wizards rulings on them.
- **Nothing hidden is named.** 218 random games: at each of the 169 trigger and 28 replacement questions, every card the asked player may not see was shuffled and the items made again. All the same. By reading: a drawn card is never named, only who drew; a permanent that went to a hand or a library is named by what everyone saw; a card in another player's hand or library reads "a hidden card", as the source and as the cause. The engine has no face-down cards yet (`ARCHITECTURE.md` keeps that debt); when it gets them, `MayName` treats exile as public and must change with the views.
- **One's own library:** `MayName` names a card to its owner even there. I found one question that reaches it: one's own commander is about to be drawn and another effect would replace that draw. 903.9b asks its owner about that card anyway (INT-17). Written in the ruling for later cards.
- **Existing fields, order and results:** `Items` is an added property on both requests; nothing else in them changed. 24 random games without the new cards, played on 0.3.67 and 0.3.68: the same number of decisions, the same ids to order, the same log length, life totals and number of permanents. A log without the new fields replays to the same state (the builder's test).
- **`PoolForAbility`** (the builder's second question): the offer, the targets, X, the sources, the payment options, the payment and the take-back all count the same mana. Played: five Crucible mana, a Dragon with "{X}{R}: …" offers X from 0 to 4 and pays; the same ability on an Ogre is refused.
- **A payment as something resolves** (the report's gap): played with Dawn of Hope's "you may pay {2}" and two Crucible mana in the pool: not payable, the mana stays; with {C}{C} beside it the player is asked. Right: that is not activating an ability (106.6).
- **`ReduceEffects`** (it broke Umezawa's Jitte at first): all 4,383 cards the compiler counts as supported, 0.3.67 against 0.3.68, 40 cards to a file: **none differs**, also with every card stamped v0.44, so that the new rules apply. One card, Archon of Sun's Grace, fails in both only because of its neighbours in the file.
- **Kentaro:** X is 0 for every way that doesn't pay the mana cost, and isn't asked (107.3b).

## A Dragon that only the Crucible can pay for isn't offered until the mana is made
True, and it is the older rule for all such mana (since 0.3.38): Haven of the Spirit Dragon and Fíli and Kíli, Joyous work the same way. No legal cast is lost: the player uses the Crucible first, picks X and the colours, and the Dragon is then offered. **But a player who only looks at which cards are marked as castable can miss it**, and a bot that only takes offered casts will. Play is told below; nothing for the engine to do.

## Findings
| # | Finding | Supported card? | Goes to |
|---|---|---|---|
| R1 | **Path of Ancestry**'s scry: the item says "When you do, scry 1." and "Path of Ancestry became the target of [the spell]". Its mana was spent on that spell; nothing was targeted | Yes (Vrondiss). Only the words; trigger and scry are right | step 0 of slice 3, with its test |
| R2 | **Duergar Hedge-Mage**'s two triggers always come together, and both items show the same text: the card with "(an ability this text doesn't describe yet)". So these two can't be told apart. The gap in the card text is older; 18 more supported cards have it, each with one trigger, so theirs can still be told apart (Argentum Armor, Frodo, is one) | Yes (Dain). Only the words | step 0 of slice 3, with its test |

Neither blocks: before this slice both questions showed only numbers, and every other label I read was right (1,459 of the 1,479 triggers on supported cards have a text of their own). Tests: `notes/left-over-2-review-probes.cs.txt`.

## The report's Magic scenarios
All three are right. The report says which test it didn't run and which row it left out.

## For Play
`notes/play-ordering-names.md`: how to show the names, the new question about colours, and the Crucible.

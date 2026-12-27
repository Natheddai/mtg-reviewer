# Review: engine PR 53, the top card of the library, hideaway (head `ca3858f`)

**Verdict: approved and merged** (`6a98e2c`), nothing to fix first. Date: 2026-12-25. Reviewer: Opus, one fresh session (Duet), which did not build it. Ruling: `ENGINE-2026-12-25-hidden-cards.md`, all rows (0 to 4), nothing dropped. Engine 0.3.76, **DSL v0.46** (still open), D110, PlayerApi **1.31.0**, O-80 new.
CI, all jobs green on the head, the 1,000 random games on the final code included: https://github.com/Natheddai/mtg-engine/actions/runs/51773790837.

**In plain terms:** Mystic Forge (Frodo) and Mosswort Bridge (Vrondiss) work whole. Only the players the rules allow see the top card, or the card under the Bridge. One old gap came to light, not made by this pull request: when a player leaves the game, a card they control but don't own stays on the battlefield instead of being exiled.

## Checked
- The whole `src/MtgEngine` diff against the ruling, the CR (305.2b, 305.3, 401.5, 406.3, 601.3, 607.2a, 607.3, 608.2g, 702.75a, 800.4a) and the Wizards rulings of 2019-07-12 and 2022-04-29; the new tests; both texts against the card data: the same words.
- **The next top card while a cost is paid** (the builder's first worry): right. `_paying` is set in one place and cleared when the spell is cast, when the payment is taken back, and at each pass of the main loop. It isn't state, and nothing but the view and the offers reads it.
- **Who may look after the Bridge changes hands** (the second): right. One method answers for the top card and one for a face-down card. The view, offers, refusals, card facts, ordering texts and previews all ask them.
- **The memory change in `Effects.cs`** (the third): two branches moved into methods of their own, the same words, so nothing it answers can differ. The logs and the card check say the same.
- **Played besides the builder's tests, all right:** a thief casts the owner's creature, instant (it goes to its owner's graveyard) and either half of an Adventure from under the Bridge, and plays the owner's land; the owner leaves with that spell on the stack; the Bridge stolen while hideaway waits (the trigger's controller looks, both may see it after); Rule of Law stops the second spell but not a land; a commander hidden under the Bridge (its owner is asked about the command zone, the others see a card back).
- **No supported card lost.** All 4,451 cards of `compiler-card-status-8bfadfb`, 0.3.75 against 0.3.76 **on the final code**, stamped v0.45 and v0.46: no answer, no reason and no text differs.
- **Format.** No compiler pin has taken v0.46: compiler `main` pins 0.3.69 (v0.45), and neither the compiler nor Play has an open pull request. v0.45 is byte-identical. So adding to v0.46 is right.

## Speed: no slower, 25% less memory
Games 20 to 22, both delivered builds in turns, fully compiled code: 1.4 s of processor time a round for each, and 574 MB allocated instead of 763 MB.

## Findings (none blocks)
| # | Finding | Real play? | Goes to |
|---|---|---|---|
| R1 | **Older, since 0.3.49.** 800.4a, last step: what a player who leaves still controls, but doesn't own, must be exiled. It stays on the battlefield, controlled by nobody still in the game. Seen with Cloudshift on a stolen creature; a card played from under a stolen Bridge is a second way there. A card on the stack in that case leaves the game instead of being exiled | only with a stolen card, and none of the four decks steals | slice 8, step 0; tests: `notes/hidden-cards-review-probes.cs.txt` |
| R2 | A preview's own copy of the game keeps a commander's name when that commander is face down under a Bridge. Nothing a seat gets shows it, and the preview can't use that card | no | slice 8, step 0 (one condition in `Redact`) |
| R3 | **For Play:** random-2 breaks on hideaway: it may answer "take none", which is refused, and the game ends. It ignores `Least` | yes, with the Bridge in a deck | `notes/play-hidden-cards.md` |

Generality: "you may cast [any spells] from the top" and "hideaway N" take any filter and any number; "total power N" is a whole shape with a free number, as D93 allows until the schema review. Playing lands from the top, the other hideaway conditions and face-down spells are O-80.

## The report's Magic scenarios
All three are right.

## For the compiler (Builder)
- **Pin 0.3.76 with v0.46** in the next slice (it holds 0.3.70 to 0.3.75): the fourteen cards already waiting and these two. Pinning it freezes v0.46; say so in STATUS.
- Forms: `COMPILER_README.md`, "Engine 0.3.76"; `shapes` `hidden-mystic-forge` and `hidden-mosswort-bridge` are whole cards to compare with. `castFromTop` needs `seeTopCard` on the same card, and "play the exiled card" needs hideaway (`v06.cardNeeds`).
- As before: Norn's Annex, Sphere of Safety, Baird and Archon of Absolution must say `defender: "youOrPlaneswalkers"`.

## For Play
`notes/play-hidden-cards.md`. **One change must come before the Bridge is in a deck** (R3); the land offer breaks nothing.

## Next
**Slice 8:** `ENGINE-2026-12-25-monarch-sneak.md`: Crown of Gondor, Leonardo, myriad at a planeswalker. One build session, a full one, with a drop order.
No Magic question for the user.

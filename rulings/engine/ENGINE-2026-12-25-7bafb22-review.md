# Review: engine PR 52, Class levels, ignored dice, Underdark Rift (head `7bafb22`)

**Verdict: approved and merged** (`638b0bb`), nothing to fix first. Date: 2026-12-25. Reviewer: Opus, one fresh session (Duet), which did not build it. Ruling: `ENGINE-2026-12-25-classes-dice-sagas.md`, rows 0 to 3. Engine 0.3.75, **DSL v0.46** (still open), D109, PlayerApi **1.30.0**, O-79 new.
CI, all jobs green on the head, the 1,000 random games included: https://github.com/Natheddai/mtg-engine/actions/runs/51762865709.

**In plain terms:** Barbarian Class and Underdark Rift (Vrondiss) work whole, and The Eternal Wanderer keeps the right creatures when a player leaves in the middle of its −4. Summon: Yojimbo is left out whole, as the plan allows; Sagas are still refused by name.

## Checked
- The whole `src/MtgEngine` diff against the ruling, the CR (401.7, 602.5, 608.2b, 706.6, 717.2, 800.4a, 903.9b) and the Wizards rulings of 2021-07-23; the new tests; both texts against the card data: the same words.
- **Ignored dice** (the builder's first worry): right. One place rolls; the lowest leave the result before anything reads it, so the sum, the results table, triggers and a roll for mana all see the kept dice only. The ignored ones are in the log for the record.
- **Levels** (the second): right. Each bar is judged as an ordinary ability at sorcery speed and each ability under it as anywhere else; it carries the level it exists from, so below that level it isn't there at all.
- **Played besides the builder's tests, all right:** the real Vrondiss beside a level 2 Class (one trigger each for one roll, the damage and the Dragon as they should be); the Class stolen with its level ability on the stack (it gains the level, the thief goes on); a Class that becomes a copy of another keeps its own level; the Rift against ward, not paid (no roll, the land is gone); taken back at the payment (the land is there, untapped); a commander whose owner, or the Rift's player, leaves while the command zone is offered; a permanent of one's own (what triggers on leaving does).
- **No supported card lost.** All 4,451 cards of `compiler-card-status-8bfadfb` (4,763 results with their tokens), 0.3.74 against 0.3.75, stamped v0.45 and v0.46, and the 200 test cards of 0.3.74: no answer, no reason and no text differs. The 62 spells the builder had broken on the way ("gets +3/+1 and gains lifelink") are among them and are back.
- **Format.** No compiler pin has taken v0.46: compiler `main` pins 0.3.69 (v0.45) and has no open pull request; Play's open PR 22 takes 0.3.70 with decks in v0.45. v0.45 is byte-identical. So adding to v0.46 is right.

## Speed: the same
Five games without the new cards, both builds in turns, fully compiled code: the same logs, processor time in the same range (2.5 to 3.4 s for 0.3.74, 2.5 to 2.9 s for 0.3.75). Memory allocated, which is exact: 0.3% more, from the one number every permanent now carries. Nothing to win back; the next plan keeps its marks off the permanent for this reason.

## Findings (none blocks)
| # | Finding | Real play? | Goes to |
|---|---|---|---|
| R1 | `PLAYER_API.md` §4y says a Class's `Level` is 1 as it enters; the code leaves it out at level 1 | no; only a wrong sentence for Play | slice 7, step 0; `notes/play-classes.md` says it right |

Generality: levels take any number of bars, any mana cost and any static or triggered ability; the extra dice any number. "Beneath the top X" and "+N/+N and a keyword" are whole shapes with free numbers and types, as D93 allows until the schema review.

## The report's Magic scenarios
All three are right.

## For the compiler (Builder)
- **Pin 0.3.75 with v0.46** in the next slice (it holds 0.3.70 to 0.3.74): the twelve cards already waiting and these two. Pinning it freezes v0.46; say so in STATUS.
- Forms: `COMPILER_README.md`, "Engine 0.3.75"; `shapes` `class-barbarian` and `rift-underdark-rift` are whole cards to compare with.
- As before: Norn's Annex, Sphere of Safety, Baird and Archon of Absolution must say `defender: "youOrPlaneswalkers"`.

## For Play
`notes/play-classes.md`. Today's Play survives both cards; bot-v1 never gains a level or uses the Rift, and the page skips a main phase in which only a level could be gained.

## Next
- **Slice 7:** `ENGINE-2026-12-25-hidden-cards.md`, Mystic Forge and Mosswort Bridge, one build session. New, in place of the two old walkthrough sections.
- **Summon: Yojimbo** is slice 9, alone, after Crown of Gondor and Leonardo (one card against two). Its rules and design stay in row 4 of `ENGINE-2026-12-25-classes-dice-sagas.md`; where each part fits: the last section of the engine's `reports/2026-12-25-b8fd9c6.md`.
No Magic question for the user.

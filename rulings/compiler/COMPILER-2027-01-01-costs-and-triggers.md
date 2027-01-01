# Compiler ruling: the newest engine, and the costs and triggers it already has

Date: 2027-01-01 · **Builder model: Sonnet. Reviewer model: Sonnet.** One slice, one session, build and review together under $25.
Advances: ROADMAP "Later" 1. No walkthrough. `CHECKLIST.md` applies. Review before it: `COMPILER-2027-01-01-e03ab32-review.md`.

**In plain terms:** "Sacrifice a creature:", "Discard a card:" and "At the beginning of combat on your turn" are common, the engine plays them, and the compiler can't read them. With those and the move to the repaired engine, about 200 more cards work, near 5,690 in all. What could go wrong: a cost that takes the wrong thing, or a trigger that goes off on the wrong player's turn. Nothing is needed from you.

**Hard limits (user, 2026-12-31):** no supported card is lost, games get no slower, bugs the user reports come first. A wrong card is worse than a missing one (C4).

## Start at once; don't wait for the next engine version
The engine slice being built (up to 347 cards the compiler reads already) needs only another re-pin when it comes. This one doesn't need it, and makes 150 more cards wait on the engine alone. Pin the newest version whose contract **and** checker folders are in `relay/` when you start (0.3.90 has both). Don't switch during the slice.

## First commit: the check of all cards, before it hits its limit
`corpus-line` took 31.5 of its 35 minutes on this head, because every card starts the checker anew. One checker run takes many cards: all 5,529 in 40 files took 66 s with four processes. Checked against today's verdicts: none passes that fails alone, and 11 fail only because the checker takes its helpers from the same file. So: batches, and **every card that doesn't pass in one runs again alone**; that verdict and reason count. `card-status.tsv` must come out the same byte for byte on 0.3.86.

## 1. Re-pin (23 cards)
- Delete `activated_extras.unoffered_target`, its line in `finished_card.py`, its tests and O-38: the 21 cards, Tawnos's Wand and Whalebone Glider come back. Script two, on a creature that fits and one that doesn't.
- **Infernal Scarring leaves**, by name: an ability given by another permanent that triggers when its own bearer dies or leaves is refused, until the pin has the repair (the review has the cause). It is the only supported card with one. If the version you pin has the repair, script the card with a single "destroy target creature" and keep it.

## 2. Costs (about 110 cards)
Joined with the costs read today, in any order: "Sacrifice a <type or subtype>", "Sacrifice two <...>" (`count`), "Discard a card", "Discard two cards", "Exile this <permanent>", "Pay N life".
- "Sacrifice a creature" may be the source itself. You sacrifice only what you control (701.21a).
- A mana ability may have such a cost (605.1a): play one (Skirge Familiar).
- **Refuse:** "another" in a sacrifice cost (the engine takes no `other` there; 178 cards, an engine ask), "at random", "Exile this card from your graveyard" (84 cards, an engine ask), "Discard a creature card" unless the manifest takes the selector, "or" between costs.

## 3. Triggers (about 45 cards)
| Printed | Watch |
|---|---|
| At the beginning of combat on your turn | your turn only, also with no attack; the target is chosen then |
| At the beginning of the end step, of each end step | every player's turn (Ball Lightning cast on an opponent's turn) |
| At the beginning of each player's upkeep, each upkeep; your first main phase | "that player" stays unread |
| Whenever you cast, a player casts, an opponent casts a <type, subtype, historic> spell | "a player" includes you. A colour is taken only where the manifest has it: 0.3.90 refuses `colors` for "a player casts a red spell" (report the count) |
| Whenever this creature deals damage to an opponent, to a player; attacks and isn't blocked | not only combat damage, unless printed |

## 4. Keyword lines with protection (27 cards)
"Flying, protection from black" on one line (Voice of Law, Paladin en-Vec, Akroma, Angel of Wrath). Each part is read today on a line of its own.

Expected names for 2 and 3: `notes/costs-and-triggers-cards-2027-01-01.tsv`. A guide, not a target.

How sure: each of the 148 different abilities in that list, hand-written, passed the 0.3.90 checker, and 13 kinds were played and work. A crude reader counted the names: read each card's other lines.

## Checked by
- **Tests:** each form with unequal numbers, each refusal above.
- **Play scripts:** one card per cost and per trigger, each able to fail: the cost not payable and payable; the trigger on the wrong player's turn or spell as the control.
- **The text check** reads each new form and notices a changed detail.
- **The reviewer** runs `tools/play_shapes.py` and reads 25 random new cards (seed: the pull request's number).

## Done when
At least 5,640 cards supported (say why if not), none lost but Infernal Scarring, scripts pass, CI green. Report with counts what still waits on the engine, and the engine asks above.

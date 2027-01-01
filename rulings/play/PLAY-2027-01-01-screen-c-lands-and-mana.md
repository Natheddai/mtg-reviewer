# Play ruling: screen C, lands and mana

Date: 2027-01-01 · **Builder model: Sonnet. Reviewer model: Sonnet.** One build session and one review session. No walkthrough.
Advances: ROADMAP "New game screen", slice C.

**In plain terms:** your lands stack into neat piles by the mana they make, everyone's mana is shown, and "Skip until my turn" stops only for things that really touch you. Cost: one build and one review. Nothing is needed from you until the link arrives.

## Start when
Screen B has merged (mtg-play PR 35). Ask the coordinator for newer bug reports first.

## First: re-pin to the engine
`relay/engine-player-0.3.89/` or later; decks unchanged. Read its `PLAYER_API.md` §4zg: the new facts are `PermanentView.Mana`, `SeatView.ManaPool`, `SeatView.MoreMana` and `StackItemView.HitsAllCreaturesOf` / `HitsAllPermanentsOf`. No new request or answer.

## Build (mtg-play `docs/SCREEN.md`, "Layout"; picture 1)
1. **Land piles.** Diagonal piles with every name showing, up to four per pile, grouped by `Mana.Colors`; lands that make several colours share a group; lands that make no mana make their own. Tapped lands go in a sideways pile beside the untapped one of the group, names level. Every land can still be clicked, and a question's choices work as now.
2. **Mana rocks and Treasures** (artifacts, not creatures or lands, that have `Mana`) sit next to the lands in their own spot; other artifacts stay where they are. Mana creatures stay with creatures.
3. **Mana shown.** Each player's floating mana by colour (`ManaPool`; restricted and kept mana marked). Opponents: "N mana ready" from `MoreMana.Total`. The player: "Mana in your pool" and "You can still tap for". Where the engine says `AtLeast`, say "at least"; each colour by itself is "up to", never a sum.
4. **"In effect now"** in the right column: one line for each permanent with a choice the view shows (`Chosen`), equal lines grouped. A choice the view does not show goes in the report as an engine ask.
5. **Skip until my turn** stops for a stack item whose `HitsAllCreaturesOf` or `HitsAllPermanentsOf` names the player. This **replaces** the stop on every opponent spell or ability with no target. The other stops stay. An item that already stopped it does not stop it again when the player presses Skip again.
6. **Left from screen A:** an empty opponent panel takes no more room than it needs, so the player's board is not a thin strip early on; a tapped attached card is shown or marked as tapped.

## Done when
- A test board: lands of one colour, of several and of none, more than four of a kind, some tapped; every name is readable and each land can be picked.
- A test that the four mana displays show the view's numbers, "at least" included, and nothing the view does not give.
- Skip tests: stops for a board wipe that hits the player, not for one that hits only others, and not for an ordinary creature spell; never sends anything but Pass.
- Screen A's check still passes at 1920x1080, normal and Large text; `verify` on real Windows 0 faults; CI green; the report gives the download link.

## Known limits (do not work around them in the page)
A spell that leaves each player only one creature is not flagged by the engine, so Skip passes it. A colour can read too high with mana that is paid for with mana, hence "up to". "All creatures get -2/-0" is flagged as hitting all.

## Readings for the user
None.

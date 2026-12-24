# Review: engine PR 42, playing cards from exile (head `a16e30c`)

**Verdict: approved and merged** (`4bb23f7`). Date: 2026-12-24. Reviewer: Opus, one fresh session (Duet), which did not build it. Ruling: `ENGINE-2026-12-24-play-from-exile.md`, walkthrough `notes/play-from-exile-walkthrough.md`. Engine 0.3.65, DSL v0.43 (still open), D99, INT-65 and INT-66, O-67 new, PlayerApi 1.21.0.
CI at the head, all green, its first full run: 1,686 tests (1,676 in `suite`, 17 minutes; 10 in `surface`), 1,000 random games in four jobs with every floor met, `dist-check`, `lint` (https://github.com/Natheddai/mtg-engine/actions/runs/51632512290).

**In plain terms:** the engine can exile cards from the top of your library and let you play them, for one of three lengths of time. Cori Mountain Monastery (Dain), Outpost Siege and Dragonhawk, Fate's Tempest (both Vrondiss) are new. They count in the deck line after the next compiler slice that uses DSL v0.43. Masterwork of Ingenuity (Dain) now gives the bonus of the Equipment it copies.
**Not built:** row 4, Mystic Forge (Frodo), as the ruling expected. It stays on the same ruling and walkthrough §7; the Builder project decides when it comes. The optional `check-card` help for Auras isn't built either.

## Checked
- The whole `src/MtgEngine` diff against the ruling, the walkthrough, `docs/INVARIANTS.md` and the CR; all new tests; D99, INT-65, INT-66 and `PLAYER_API.md` §4p. The three card files against the stored card texts and every Wizards ruling on them. Every risky case of rows 1 to 3 is tested; what is played with a stand-in is below.
- **When permission ends** (the builder's first question): right. "This turn" and "until the end of your next turn" end at cleanup (514.2), "until your next end step" as that step begins (500.4), so nothing can be played in response. The end is looked up when it comes, never worked out ahead. Played besides: Dragonhawk entering in your end step with an extra turn next (the extra turn's end step), a permission given on an opponent's turn.
- **What an entering copy's abilities are read from** (the second question): right. For all **438** supported artifacts, creatures and enchantments with a static or replacement ability, a second real one and a copy of the first were compared: the same effects, power, toughness, keywords and triggers for every one. A graveyard ability still reads the printed card.
- **Playing from exile equals playing from hand.** Every supported card, once from hand and once from exile: the same offers and the same log, lands included. Seven differ, and rightly: channel and the like work only from the hand. Spells with {X}, modes and a gift ask their questions from exile too.
- **Older cards play as before.** All 4,290 cards that compiler `7a002ab` counts as supported keep their verdict in `check-card` (0.3.64 against 0.3.65; three cards get another note on how they were driven). Of 64 random games, seeds 0 to 63, 56 are byte for byte the same; the other 8 are the ones whose decks this slice changed.
- **Cases the slice had no test for,** played here and right: another player takes Dragonhawk after its ability was made; Dragonhawk dies, comes back and is copied in one turn (each ability counts its own cards); your commander among the exiled cards, moved to the command zone (not counted) or left (counted); two Sieges with Dragons and one creature leaving; both Sieges returned to hand with no creature (nothing).
- **Stand-ins:** nothing in the engine takes control of an enchantment, so a Siege that changes controller is a creature with its abilities; two Dragonhawk abilities in one turn are "enters, then attacks". Both are fair.
- **Ablations:** the seven in the tests, and one made in the code ("your next end step" on anybody's turn): its test fails, and no other.
- **DSL v0.43 only gained fields** since 0.3.64, and v0.42 is untouched. No compiler branch or pull request uses v0.43 yet, so it is still open.

## Speed
No slowdown. Seeds 14 to 20, the same 41,271 events, four runs each side by side: 0.3.64 11.8 s on average, 0.3.65 11.6 s.

## Findings, none blocking
| # | Finding | Supported card? | Goes to |
|---|---|---|---|
| 1 | **A damage source that has left is read as having no colour.** A red creature dies and its own trigger deals damage: Torbran doesn't add 2, and the trigger may target a creature with protection from red. Old, not from this slice. O-42 says such a source has its printed colours; the code gives it none | **Yes: Torbran (Dain) with a red source that is gone, and protection from a colour** (Hand of Honor, Commander's Plate, Sword of Fire and Ice, Akroma's Memorial) against the same | casting while resolving, step 0; two failing tests ready |
| 2 | When a source changed controller after its ability was made, lifelink and "a source you control" go by the ability's controller, not the source's (702.15b). Old | in theory only: it needs a stolen source with lifelink | the same step 0, not required |

The tests and the two sweeps are in `notes/play-from-exile-review-probes.cs.txt`.

## The report's Magic scenarios
All three are right.
1. Dragonhawk with two more creatures of power 4: three cards exiled, a land and a spell played, 2 damage to each opponent for the last one, which can't be played any more once the end step has begun (500.4; ruling 2024-07-26).
2. Cori used on an opponent's turn lasts through your turn after it; on your own turn, through your next one, and an extra turn counts as that (514.2).
3. A Siege with Dragons and two of your creatures destroyed together: two triggers (603.10a).

## Generality
`exileTop` takes a number or a counted amount and any of the three durations, in spells, triggers and activated abilities, so by the ruling's count it holds the exile half of about 160 legal cards. "Choose A or B" takes any words, for triggered abilities. `delayed` is narrower on purpose: only "at your next end step, N damage to each opponent for each card still exiled"; the general form, a delayed ability with any effect, is for the slice that needs it. Refused by name: "you may cast" only, filters, "without paying", another player's library, face down, "for as long as it remains exiled".

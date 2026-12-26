# Review: play 0.8.0 (mtg-play PR 24, head 7dfda3b, merge 9ca8be7). Approved

Ruling `PLAY-2026-12-25-sixteen-cards.md` plus the user's later messages (old version running, bot-v1 default, scry order, "Known problems", finish check). Full read of the player surface and agents at 9c61c14, then each later commit.

## Checked
- `engine/0.3.78` and `decks/` are byte-identical to the relay. 296 of 305 card names.
- Bots and new pages read only the seat's view and previews. Scry sends both piles in the chosen order; ablation (top pile forced to library order) fails 2 tests.
- Old version running: the Windows check opens 0.8.0 over 0.5.0, 0.6.0 and 0.7.0, with and without a game. Reload keeps the game; the stop timer counts ticks, so sleep does not use it up (not run on a sleeping PC).
- The test changes after the first red run keep their assertions. The reload check waits for a pending auto-pass; its comparison is unchanged.
- Mask of Memory: the deck file has the form `COMPILER_README.md` "Engine 0.3.78" asks for (the Mask's own trigger), so its Known problems line is rightly gone.
- Finish line 954 of 1,000 (seeds 12000-12999) on 9c61c14; later commits touch tests, the verify check and page text. CI and verify-windows green on 7dfda3b, 0 faults.
- Longest wait for the bots: 1.4 s in the four full games, 11.6 s in the stress run (6.5 s on 9c61c14). Probably conceding (slowest 13 s), not confirmed.

## Accepted as is
- The finish check warns, not fails, while 7 deck lines besides the two banding lands are replaced.
- The report lacks the download link, the card names and the bug-report steps the ruling asked for; the thread gave all three to the user.

## Carried
- Engine asks: (1) no event for a search (nothing to take, or another player's), so the log can't say it (O-21). (2) CR 404.3: confirmed, no request lets an owner order cards that reach a graveyard at once (`Decisions.cs` request types, `PLAYER_API.md` 0.3.78).
- Next Play slice: a browser that unloads the tab for 3 minutes would stop the program (from the code; not tried). "Who is thinking" during a long concede not checked by eye.

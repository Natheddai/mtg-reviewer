# For Play: Mystic Forge and Mosswort Bridge (engine 0.3.76, PlayerApi 1.31.0)

From the review of engine PR 53. Relay: `relay/engine-player-0.3.76/`, `PLAYER_API.md` §4z. Card format 0.46.

## What happens today
Play 0.7.0 on engine 0.3.76, eight copies of the Forge in the Frodo deck and eight of the Bridge in the Vrondiss deck.
- **random-2 (and random-1) breaks games.** Hideaway asks for exactly one card (`LibraryLookRequest.Least` 1); `RandomAgent` draws 0 or 1 and never reads `Least`. "None" is refused and the game ends with `agentError`: 4 of 6 games. With the one-line fix below: 14 of 14 games finished, every one replayed, no answer refused, and 2 more with two bot-v1 the same.
- **bot-v1 survives.** It takes the first card offered. It scores a spell on top of its library like one in hand, so it casts from there. It never uses the Bridge's last ability or the Forge's exile ability: neither has a role.
- **The land offer breaks nothing.** A `FreeCastRequest` can hold a land (`FreeCastOption.Land`, mana value 0). bot-v1 takes the option with the highest mana value, a land too when it is alone; random picks any; the page offers it. Playing it uses the turn's land play, and a bot that then looks for a land to play is simply offered none.
- **The page** offers a cast from the top of the library as a loose button. It doesn't show the top card when it can't be cast, and a card back in exile has no name: an empty line in the exile list, and a log line " was exiled" without a card.

## What to change
1. **Before the Bridge is in any deck:** `RandomAgent`, `LibraryLookRequest` without groups: take at least `Least`. `rng.Subset(r.Eligible, Math.Max(r.Least, rng.NextInt(most + 1)))` keeps every older game's draws. A test: `Least` 1, both random agents, 20 seeds, always one card.
2. **The page shows the top card** when `Self.LibraryTop` isn't null, beside the library count. It is null again while a cost is being paid: show nothing then, it isn't an error.
3. **A card back** for an exiled card with `FaceDown` and an empty `DefinitionId`: "a face-down card (Mosswort Bridge)", the name from `ExiledWith` while that permanent is there. In the exile list, the log lines for a card that came to exile or left it, and the bug report. Never look up facts for "".
4. **The page's words:** with `FaceDown` on the look, "Exile one of these face down" instead of "Take ... into your hand"; for an option with `Land`, "Play" instead of "Cast", and "Play nothing".
5. **bot-v1, two roles:** `mosswort_bridge#0` (the ability that plays the card): in its own main phase, with total power 10 or more among its creatures and a card of its own under that Bridge that it can use. `mystic_forge#0` (exile the top card): in its main phase when `LibraryTop` can't be cast from there and isn't a land it needs, and it has life to spare.
6. **bot-v1 at hideaway:** the card with the highest mana value, not the first.

The engine's log names hidden cards, as it does draws. It is for the runner and the record: never show it to a seat.

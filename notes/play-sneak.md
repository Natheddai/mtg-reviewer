# For Play: Crown of Gondor and Leonardo, Sewer Samurai (engine 0.3.77, PlayerApi 1.32.0)

From the review of engine PR 54. Relay: `relay/engine-player-0.3.77/`, `PLAYER_API.md` §4za. Card format 0.47.

## What happens today
Play 0.7.0 on engine 0.3.77, eight copies of each card in the Slow Samurai deck, 15 games (bot-v1, random-1 and random-2 mixed): no game broke, no answer was refused, every replay matched. The bots cast both cards.

## What is new
- `PlayerView.Monarch`: the seat that is the monarch, or null. Everybody sees it.
- A cast can be offered in the player's own declare blockers step: that is sneak. When a card can be cast in another way at the same moment, `AlternativeCostRequest` has an option of kind `sneak`.
- `AbilityCostChoiceRequest` with `CostKind` `return`: which unblocked attacker goes back to its owner's hand. Asked only when there are two or more. Any option is legal, and cancel takes the cast back.
- A bot that works out a price itself from the printed cost can try a sneak it can't pay, and is refused: use the offer's own price. Play's bots do.

## What to change
1. **The page shows who is the monarch,** beside that player's name.
2. **The page's words:** kind `sneak`: "Sneak: pay {2}{W}{W} and return an unblocked attacker". `CostKind` `return`: "Return which attacker to its owner's hand?" With one unblocked attacker nothing is asked, so the offer itself must say that the creature goes back.
3. **bot-v1 and sneak:** worth it when the returned creature is small or has an ability on entering; not when it hits harder than the one that comes in (Leonardo deals 6). Return the attacker with the least power whose player or planeswalker is worth hitting: the new creature attacks the same one. Today it takes the "cheapest" by its own table, which knows nothing of what is attacked.
4. **bot-v1 and the crown:** being the monarch is a card each turn. Count it when choosing whom to attack (one hit takes the crown) and when keeping blockers home.

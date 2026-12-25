# For Play: the first planeswalker cards (engine 0.3.74, PlayerApi 1.29.0)

From the review of engine PR 51. Relay: `relay/engine-player-0.3.74/`, `PLAYER_API.md` §4w (0.3.73) and §4x. **Wanted before Play takes a deck file with The Wandering Emperor, The Eternal Wanderer, Banishing Slash (Slow Samurai) or Druid of Purification (Vrondiss);** card format 0.46. Nothing changes while no deck has them.

## What happens today
Play 0.6.0 on engine 0.3.74, the two decks filled with five to ten copies of each card: 16 games with random-1 and random-2, 8 with two bot-v1 and two random-2. **No game broke, every one replayed, no answer was rejected** (three targets were refused and chosen again, which Play does by itself). So these cards are safe on today's Play, but badly played:
- **bot-v1** never uses a loyalty ability: none has a role in its profile. Banishing Slash has none either, so by its code it casts it as a plain spell and takes **its own** permanent as the target when it can. For the Wanderer's −4 it keeps the **first** creature listed, for itself and for the others; for the Druid it destroys the first permanent listed, which can be its own.
- **Bots never attack a planeswalker.** When a person attacks one of bot-v1's, it blocks with everything it has: `BotV1Combat.cs` rebuilds the attacks from the player alone, and the preview refuses them.
- **A person** can't attack a planeswalker, can't decline the Druid's "may" (`Prompts.cs` asks for exactly `Count`), and sees no loyalty.
- **The page passes too early.** While others attack, with an empty stack, `SomethingHappening` stops only from blocks on. The Wandering Emperor is made for the moment before.

## What to change
1. **`ChooseObjectsRequest.Min`** (bots and page): with 0, choosing nothing is allowed. The Druid: an opponent's best artifact or enchantment, else nothing; never one's own.
2. **`ChooseObjectsRequest.ForPlayer`:** the answer is the creature that player **keeps**. Itself: its best. Others: their weakest.
3. **`AbilityTargetsRequest.Min` 0:** no target is a real answer. The Emperor's +1 with no creature of one's own: none, never an opponent's. The Wanderer's +1: an opponent's best artifact or creature, else none.
4. **Attacks on planeswalkers.** An attack is `AttackAssignment(creature, Defender) { PlaneswalkerId }`; offers are in `AttackerOption.Planeswalkers`. Keep `PlaneswalkerId` wherever an attack is rebuilt or copied: `BotV1Combat.cs` lines 158, 193, 209 and 282 (for the last, `PermanentView.AttackingPlaneswalker`), `Prompts.cs` 848. Never more creatures than `MaxAttackers`: the whole attack is refused.
5. **Goad with a limit:** `DeclareAttackersRequest.MustAttackTogether` says how many of the named creatures must attack; `MustAttack` is then empty. If the bot's attack has fewer of them, take `Suggested`. This adds to `notes/play-goad.md`.
6. **Loyalty abilities:** offers with `LoyaltyChange`, one a turn for each planeswalker. bot-v1 needs a role for each of the six; for Banishing Slash `removal` will do. It passes on every other player's turn (`BotV1Agent.cs` 391), so it can use the Emperor only on its own; that is legal.
7. **The page:** loyalty on the card, the change on the button, a planeswalker as something to attack with its limit. `NeedsSorceryTiming` counts every ability of a planeswalker as sorcery speed; not so for The Wandering Emperor in the turn she entered. Stop when attackers are declared against the person or their planeswalkers and an offer exists.

**A test:** each request above for each agent; an attack on a planeswalker of bot-v1 with one attacker, and what it blocks with.

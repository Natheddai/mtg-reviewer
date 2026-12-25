# For Play: creatures that must attack (engine 0.3.71, PlayerApi 1.26.0)

From the review of engine PR 48. Relay: `relay/engine-player-0.3.71/`, `PLAYER_API.md` §4u. **Needed before Play takes a deck file with Glóin, Dwarf Emissary** (the first card that goads; card format 0.46). Until then today's Play is safe, also on this engine.

## What happens today
Played with play 0.6.0 on engine 0.3.71 and a Dain deck with Glóin: the engine refuses an attack that leaves a goaded creature home or sends it at the wrong player, with the reason ("... is goaded and must attack P1 or P3"). It corrects nothing, and the question stays open.
- **random-1, random-2, bot-v1: the game ends there with `agentError`** (they have no second try for this question). No endless loop.
- **A person:** the page shows the reason and asks again. Nothing breaks, but it counts as a rejection.

## What to change
**1. Every bot, as the last step of its attack answer.** For each `LegalAttackers` entry with `MustAttack` set: if the bot's answer sends that creature at a player in `MustAttack`, keep it; otherwise replace it by that creature's own entry in `DeclareAttackersRequest.Suggested`. Use `Suggested`, not the first player of `MustAttack`: with planeswalkers (a later engine) the free choice may not be a player. Tried in the review with bot-v1 and random-2 on the games that failed: they play on.

**2. `AttackCosts.Affordable` and `Free`** take creatures out of the attack when it costs too much. Taking out a goaded one makes the attack illegal, and `Affordable` then takes out every creature that costs something. Put the `Suggested` entry in its place instead, **before** the preview is asked again. The same after a cancelled payment (`_noTaxTurn`).

**3. bot-v1's previews.** The preview refuses an illegal attack like the game does, and bot-v1 reads a refusal as "unknown", so with one goaded creature it attacks with nothing else either.
- `Attack`: a creature that must attack isn't a candidate. Choose its player among `MustAttack`, and add all of them to every proposal that tries another creature.
- `KeepBlockersHome` never takes one out of the attack.
- `KeepBlockersHome` lets the strongest opponent attack bot-v1 with everything. A creature of theirs that **bot-v1** goaded (`PermanentView.GoadedBy` holds its seat) must attack somebody else when it can for free: send it there in the proposal.

**4. The page.** Mark creatures that must attack and start with `Suggested` filled in; the button "No attacks" isn't legal then. Show `GoadedBy` ("goaded by ...") and `NoCombatDamage` ("deals no combat damage this turn", Dwarven Vigilantes) on the card.

**A test:** one goaded creature for each agent, with two opponents, one of them the player who goaded; the same with an attack cost on the other one.

Dáin and the Vigilantes ask nothing new: a target, and a "you may".

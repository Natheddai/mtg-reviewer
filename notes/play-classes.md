# For Play: Barbarian Class and Underdark Rift (engine 0.3.75, PlayerApi 1.30.0)

From the review of engine PR 52. Relay: `relay/engine-player-0.3.75/`, `PLAYER_API.md` §4y. Card format 0.46. **Nothing breaks without these changes;** they make the two cards (Vrondiss) worth playing.

## What happens today
Play 0.6.0 on engine 0.3.75, the Vrondiss deck filled with eight copies of each, at two of the four seats: 8 games with random-2, 8 with two of each bot. **No game broke, every one replayed, no answer was rejected.** Six more with bot-v1 alone, to count what it uses.
- **bot-v1** casts the Class and rolls its extra die, but never gains a level and never uses the Rift: neither ability has a role. The Rift stays a plain land for it.
- **random-2** uses both, the Rift as often on its own permanents as on others'.
- **A person** can use both. But the page passes your main phase by itself when gaining a level is all you could do: `NeedsSorceryTiming` (`Prompts.cs`) looks for "only as a sorcery", and the sentence of a level is just "{1}{R}: Level 2".

## What to change
1. **The page stops for a level:** `NeedsSorceryTiming` says yes for an ability of a permanent with the subtype Class.
2. **The page shows the level:** `PermanentView.Level`. It is **null at level 1** and for everything that isn't a Class (`PLAYER_API.md` §4y says 1; the engine's next slice corrects the page). So: a Class with null is level 1.
3. **bot-v1, a new role `level`** for `barbarian_class#0` and `#1`: in its second main phase, with mana left over, after spells. `draw` scores like that today.
4. **bot-v1, a new role for the Rift's second ability:** `removal` exists only for spells and triggers; `Score` gives an activated ability 0 for it. Use it as removal on an opponent's best artifact, creature or planeswalker without ward, in its own main phase, and only with more lands than it needs (the land is gone for good, for six mana in all).
5. **The Class's trigger** (level 2) asks for a creature you control: the best attacker, before attacks. Any choice is legal.

Dice that are ignored need nothing: results hold only the dice that count.

**A test:** bot-v1 with a Class and four spare lands reaches level 3; with a Rift and eight lands it aims at an opponent's permanent, never its own; the page stops at a main phase where only a level is offered.

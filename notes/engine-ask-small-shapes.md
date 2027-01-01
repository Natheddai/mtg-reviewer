# Engine asks: small shapes (1 to 5: 46 cards, compiler PR 46's review; 6 to 10: compiler PR 47's review, 2027-01-01)

Found by swapping one printed line for one we read, or by writing the card's data by hand, and running the 0.3.97 checker. In every card below nothing else is missing. Counts are cards finished.

| Ask | Cards | The engine says today |
|---|---:|---|
| 1. Printed `colors: []`, for devoid | 21 | `'colors' must not be empty` |
| 2. `colors` in an `anyOf` member of a target ("target white or black creature") | 10 | `'colors' not legal at position anyOfMember` |
| 3. Position `looked` takes `anyOf`, `colors`, `notTypes` | 8 | not in the manifest's `looked` |
| 4. "It" is the enchanted or equipped creature a trigger watches (`ref: triggerObject` for `isDealtDamage`, `blocks`, `becomesTapped` of the host) | 5 | `needs a watcher of 'attacks' or a 'partner'` |
| 5. `stats` in an `anyOf` member of a described target ("artifact, enchantment, or creature with power 4 or greater") | 2 | `implemented for spells only` |

1. Void Grafter, Slaughter Drone, Havoc Sower, Maw of Kozilek, Gravity Negator, Essence Depleter, Reality Hemorrhage, Slip Through Space, Stalking Drone, Vestige of Emrakul, Unfathomable Truths, Kozilek's Translator, Prophet of Distortion, Territory Culler, Deepfathom Skulker, Oblivion Strike, Complete Disregard, Kozilek's Shrieker, Chittering Dispatcher, Blinding Drone, Snapping Voidcraw. Devoid is a characteristic-defining ability (604.3, 702.114a), so the card is colorless in every zone. "If a card loses devoid, it will still be colorless" and "If that happens, it's just the new color" (Wizards, 2015-08-25, `tools/card_rulings.py Blisterpod`). A card printed with no colour says exactly that. Its colour identity still comes from its mana cost (903.4). 110 more cards with devoid wait for other parts too.
2. Sky Weaver, Hate Weaver, Spirit Weaver, Rage Weaver, Might Weaver, Escape Routes, Wilderness Hypnotist, Sootstoke Kindler, Deathmark, Celestial Purge. A gold creature that is one of the two is legal.
3. Boromir, Gondor's Hope; Definitely Not a Turtle; Dragonologist; Frontier Seeker; Skalla Wolf; Staunch Crewmate; Tezzeret's Gatebreaker; Wandering Mind ("a Human or artifact card", "a noncreature, nonland card", "a blue or artifact card"). Then `lookTop` in a spell and in an activated ability: about 12 more, like Commune with Spirits, Adventure Awaits, Brightwood Tracker. That second half only if it is as small.
4. Mire Blight, Mortal Wound, Dwindle, Cryoshatter, Hot Soup ("When enchanted creature is dealt damage, destroy it"). The creature, not the Aura, even if the Aura has left.
5. Exorcise, Make Your Move. Only the creature needs the power; an artifact creature with power 1 is legal as an artifact.

## 6 to 10, from compiler PR 47 (0.3.98 checker)
One card each was written by hand by the builder and refused. "Up to" counts the cards whose only unread sentence is of this kind; the others were not tried.

| Ask | Cards | The engine says today |
|---|---:|---|
| 6. Damage to the trigger's object ("Whenever a creature attacks or blocks, ~ deals 2 damage to it") | up to 9 | `effect 'damage' with target 'triggerObject' is not an implemented shape` |
| 7. `anyOf` in a trigger's source ("another nontoken artifact creature or Vehicle") | 1 | `selector 'source' has no engine shape yet` |
| 8. `not` in `activateIf` ("only if you control no creatures and only once each turn") | 1 | `condition 'not' not implemented` |
| 9. "Activate only during your upkeep" in `activateIf` | up to 4, and Gate to Phyrexia | `step` knows `endOfCombat` alone |
| 10. The checker's own board: the card is read, and the test game can't be set up | 28 | see below |

6. Powerstone Minefield (written by hand); Ashmouth Hound, Circle of Flame, Inferno Elemental, Kolaghan Aspirant, Ornery Goblin, Raking Canopy, Skewer Slinger, Somberwald Vigilante (not tried).
7. Canoptek Spyder. The creature must be an artifact; the Vehicle need not be a creature.
8. Security Detail. Both limits, or the card is wrong.
9. Gate to Phyrexia (also once each turn); Eternal Dragon, Hammer of Bogardan, Life Matrix, Llanowar Augur (not tried).
10. Status `checker-fail` in `relay/compiler-card-status-687b78c/`. By message: "Sequence contains no elements" 12 (Crown of Flames, Cage of Hands: perhaps an Aura's own ability; not looked into); "does not apply to its affected helper" 4 (Elesh Norn, Grand Cenobite; Marwyn, the Preserver); "is not in your graveyard" 3; nothing to sacrifice 2; "BecomesTarget never placed" 2; and five alone: Betrayal, Frostbite Pyromental, Nahiri's Machinations, Overseer of the Damned, Skemfar Avenger ("fixed target 105 not among options": a `dies` trigger on `anySubtypes` gets a creature of neither type; its three scripted games are right). A card counts only once its game is right: read each, don't just let it pass.

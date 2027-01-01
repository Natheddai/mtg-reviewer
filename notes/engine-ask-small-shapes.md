# Engine asks: five small shapes, 46 cards (compiler PR 46's review, 2027-01-01)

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

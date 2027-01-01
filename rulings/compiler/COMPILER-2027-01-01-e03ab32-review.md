# Compiler review: Auras, cycling, group bonuses, prowess, exalted, modes (0.3.86, PR 41)

Verdict: **approve.** Reviewed at `e03ab32`, merged as `0115f82`. Ruling: `COMPILER-2026-12-31-auras-cycling-groups.md`.

**In plain terms:** 473 more cards, **5485** in all, none lost or changed. All 473 are read right. One of them doesn't always play right, and the cause is in the engine: Infernal Scarring ("When this creature dies, draw a card", given by an Aura) doesn't draw when its creature is destroyed by a single spell or sacrificed. It does draw after lethal damage or when all creatures are destroyed. One card, so it doesn't hold up the merge; the next slice leaves it out until the engine is mended.

## The second 50 random cards (`random.seed(41)`, names sorted)
Read against the printed text and the rules: **all 50 are compiled right.** Nothing in them that the games below found dead.

Akroma's Blessing; Anaba Spirit Crafter; Aqueous Form; Barkhide Mauler; Beneath the Sands; Caustic Tar; Chant of the Skifsang; Compulsory Rest; Coppercoat Vanguard; Daggermaw Megalodon; Divine Transformation; Eladamri, Lord of Leaves; Eternal Thirst; Feast of the Unicorn; Fishliver Oil; Flight; Flight of Fancy; Gideon's Memorial; Goblin Champion; Hardlight Containment; Hostile Realm; Hundroog; Igneous Pouncer; Jeskai Windscout; Jungle Weaver; Lightning Talons; Mistral Singer; Moaning Wall; Night of Souls' Betrayal; Noble Hierarch; Nurturing Bristleback; Primal Frenzy; Recumbent Bliss; Rejuvenate; Ridge Rannet; Sandbar Serpent; Sheltered Thicket; Sheltering Boughs; Shimmering Barrier; Shoreline Ranger; Spawning Grounds; Staggering Insight; Sticky Fingers; Two-Headed Sliver; Umara Entangler; Unholy Strength; Verdant Embrace; Winged Sliver; Wirewood Guardian; Zagoth Triome.

## The user's 100 random cards
**All 100 are compiled right.** Two of the first 50 had an ability the engine never offered: Dwarven Warriors and Escape Tunnel. They were taken out before the merge, and the engine is mended since 0.3.90, so they come back with the next slice. The first 50 (`random.seed(40)`, `COMPILER-2026-12-31-3a82d78-review.md`):

Amphin Pathmage; Anaba Ancestor; Barbarian Lunatic; Battleflight Eagle; Bloodfire Dwarf; Boltwing Marauder; Briarpack Alpha; Brindle Boar; Castle Sengir; Compassionate Healer; Daru Encampment; Daybreak Charger; Dwarven Warriors; Elemental Masterpiece; Escape Tunnel; Expanded Anatomy; Fires of Yavimaya; For the Emperor!; Garrison Griffin; Heart of Ramos; Implement of Improvement; Intrepid Provisioner; Jadecraft Artisan; Lyla, Holographic Assistant; Marble Chalice; Mardu Roughrider; Marneus Calgar; Network Disruptor; Oracle's Restoration; Pious Wayfarer; Quake, Agent of S.H.I.E.L.D.; Rage Thrower; Reckless Ransacking; Rollick of Abandon; Scale of Chiss-Goria; Shocking Sharpshooter; Shrouded Shepherd; Smaug the Magnificent; Spawn of Thraxes; Spider-Man, Web-Spinner; Stormscape Apprentice; Sunscorched Desert; Tam, Observant Sequencer; Tooth of Ramos; Torch Courier; Touch of Invisibility; Trailblazer; Warden of the Eye; Weather Maker; Whitewater Naiads.

## The fault, in the engine (0.3.86 to 0.3.90)
- **Cause:** `DetectZoneTriggers` in `Engine.cs` reads a departing permanent's own abilities in the state before it left only when several leave at once (state-based actions, "destroy all"). A single one is read after it left, when the Aura no longer gives it anything (603.10a looks back).
- **Tried in a scratch copy:** before the line that handles an entering object, `else if` the object left the battlefield and `LeaverView(mv)` holds it, take `selfProbe` and `view` from there. Infernal Scarring then draws in all three cases and not when its creature is exiled. The engine's own tests were not run on it.
- **Who else:** no other supported card has a granted "dies" or "leaves the battlefield" ability of its own. It is in `notes/more-cards-ranking-2026-12-31.md` for the engine lane.

## Checked
- **No older card changed:** of 32,502 cards, compiled at `main` and at the head, 1306 differ and none of them was supported.
- **All 473, whole kinds at once:** a second reader of my own, written from the printed text without the compiler, gives the same facts for every card: cost, types, power, toughness, colour identity; what each of the 207 Auras may enchant; 209 bonus lines on a host and 61 on a group ("all", "other", "you control", "your opponents control", tokens, untapped); 144 cycling abilities, their cost and what they search for; 39 prowess and 23 exalted. I also read all 473 texts and every distinct ability in the data.
- **Played:** 52 test games with 49 of the cards, on abilities given to a creature, a land and an opponent's creature, an Aura sacrificed by its own controller, landcycling for a Halfling, the lone attacker with two kinds of exalted bonus, both modes of a "one or both" spell, and ward, shroud and protection from an Aura. Only Infernal Scarring failed.
- **The text check can fail:** 3,263 single details changed (target, owner, "other", number, cost, limit, trigger, what is searched): every one noticed. Both blind spots of the last review are closed.
- `tools/play_shapes.py`: 52 of 52. It called "attacking or blocking" broken because it aimed at a creature standing still; it now leaves that one out and says so (Dawnray Archer's script and a game with Gideon's Memorial cover it).
- **CI** on the head: tests on 3.10 and 3.13 (15 minutes), lint and `corpus-line` green, no new warnings.

## Findings that don't block
1. Infernal Scarring, above: refused by name in the next slice until the pin has the repair.
2. "Can't attack or block" from an Aura is a keyword in the engine, so an effect that removes all abilities would lift it, which the rules don't do. No pair of supported cards was found to matter; already in the builder's report.
3. `corpus-line` took 31.5 minutes of its 35, up from 17 to 22. The next slice would hit the limit, so it opens with the repair: many cards in one checker run, tried here on all 5,529 compiled cards in 66 s with the same verdicts once the few that fail are run alone.

Cost, estimates: build $11.56, review about $11.

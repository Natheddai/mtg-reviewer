# Compiler review: two or three effects in one ability, snow lands, engine 0.3.96 (PR 45)

Verdict: **approve**. Reviewed at `6cb3dc7`, merged as `5c1f6a4`. Ruling: `COMPILER-2027-01-01-effect-lists.md`.

**In plain terms:** 354 more cards, **6754** in all, none lost. Every new card was read against its printed text, and all are right. Nothing is needed from you.

## Checked
- **The list:** the 6400 cards of `main` are all still supported, and `compare_cards.py` shows no change in any of their data. 354 are new, 45 of them on neither of the ruling's lists.
- **Those 45 and 50 random others** (`random.Random(45)`, names sorted, without the 45) in full: all right. **The other 259** by text and data, one of each form and every number, type and cost by script: all right. The printed texts are the official file in `relay/oracle/`; `engine-card-data-20261127` holds only 301 cards.
- **Who or what a later effect acts on:** "it" and "that creature" after a target are that target, word for word; after an effect on the card itself, the card (Kappa Cannoneer, Iron-Shield Elf); in "whenever a creature enters, it gets ...", the one that entered (Ogre Battledriver, Hawkeye, Trick Shot); "whenever enchanted creature attacks, it deals", the creature (Extra Arms). "You" is always the controller. No new card has "its controller". Order is the printed one: discard, then draw on Drowned Rusalka alone.
- **Groups:** no new card puts "can't block", "can't attack" or "can't be blocked" on a group. All such uses have one target or the card itself.
- **"Other creatures"** (a finding of the engine's builder, PR 78): misread on Exhilarating Elocution and In Oketra's Name only, and neither is supported. All 6754 supported cards and the 702 waiting ones were searched. Cause and mend: the next ruling.
- **Games:** all 329 scripted checks pass. `tools/play_shapes.py`: 253 of 253 on the targets and groups of the new cards; what it can't play (untap, attacking or blocking targets, a color) was read.
- **GitHub's four parts** run 3, 21, 1507 and 2193 tests: 3724, as many as the whole suite holds, in 102 files, on both Python versions. The longest part takes under 10 minutes (one job took 38).
- **CI** on `6cb3dc7`: all 13 checks green, no new warning. Checker, manifest and schema are the relayed 0.3.96 files, byte for byte.
- **Ablation:** the mend of Fearless Fledgling taken out: two tests fail by name.
- **No slowdown:** no supported card's data changed and the engine's speed was measured in its own review; GitHub's check of all cards takes 5 minutes (6 at PR 44).

## Found
No fault. Not tested in a game, as the builder says: an Equipment that *may* attach itself (all four such cards are Kindred, so none is supported).

## The 50 random cards
Aethershield Artificer; Aim High; Altac Bloodseeker; Appetite for the Unnatural; Arni, Humble Scribe; Assassin Den; Bloodcrusher of Khorne; Bloodfire Mentor; Bright Reprisal; Bull's Strength; Burning Cloak; Burning-Yard Trainer; Captain's Defense; Cathodion; Daredevil's Billy Club; Darkwater Egg; Dissolve; Dragonscale Boon; Dwarven Berserker; Eel-Hounds; Evasive Maneuvers; Glidedive Duo; Gnottvold Slumbermound; In the Web of War; Inquisitor Greyfax; Inspired Sprite; Inspirit; Kalastria Healer; Leonin Vanguard; Maze Skullbomb; Midnight Reaper; Mugging; Natural End; Neva, Stalked by Nightmares; Obsessive Stitcher; Pactdoll Terror; Power Matrix; Priest of Urabrask; Riverguard's Reflexes; S.H.I.E.L.D. Spy Kit; Seedcradle Witch; Serrated Scorpion; Shake the Foundations; Silverstrike; Spider-Man, Peter Parker; Spirit of Malevolence; Starnheim Memento; The Vision and Scarlet Witch; Towering Viewpoint; Wose Pathfinder.

## The next slice
`COMPILER-2027-01-01-described-groups.md`: the move to engine 0.3.97, about 239 cards; it waits for that version in `relay/`. Looked for first: a group of 100 cards for the compiler alone. There is none. `tools/bucket_rank.py` shows 56, most of them known false hits; "look at the top cards" gives 18 that were tried and about 12 more, so they are its second part.

## Cost
Build $12.76 (its own counter). Review: the next reviewer adds it.

## Magic scenarios to check
- Solemn Offering, and its target is gone: no life either (608.2b).
- Slimy Dualleech on a creature with power 2: it gets +1/+0 and still gains deathtouch, though its power is now 3 (608.2c).
- Su-Chi dies: its mana waits on the stack, and you can respond.

# Compiler review: every permanent a card describes, lists in "look at the top cards", engine 0.3.97 (PR 46)

Verdict: **approve**. Reviewed at `dd6c2b7`, merged as `660c218`. Ruling: `COMPILER-2027-01-01-described-groups.md`.

**In plain terms:** 255 more cards, **7009** in all, none lost. Every new card was read against its printed text, and all are right. Nothing is needed from you.

## Checked
- **The list:** the 6754 cards of `main` are all still supported. All 6754 compiled by both versions: no difference in any card's data.
- **50 random new cards** (`random.Random(46)`, names sorted) **and the 25 on neither part of the ruling's first list** in full, 67 together: all right. **The other 188** by text and data, in 148 forms: all right. Printed texts: `relay/oracle/`, the same file as the compiler's; `engine-card-data-20261127` holds only 301 cards.
- **Who is in the group:** "creatures you control", "your opponents control", everyone's ("attacking creatures", "all Zombies") are kept apart. Both effects of one sentence name the same group; only Sight of the Scalelords has a size in it, and its second effect can't miss a creature, since +2/+2 only makes toughness larger.
- **"Other"** (`finished_card._others`): all 7009 supported cards searched; the 19 with "other" in a spell or a later effect mean other than the source, or one target named once. In Oketra's Name and Exhilarating Elocution stay refused.
- **The order of questions** in `oracle_effects._effects` (lists, a group, one target) is the engine's in `ManifestOracle.cs.txt`, compared line by line.
- **"A permanent card"** without Battle: right as things stand. No card with that type can be in a supported deck, as the engine has no such type (110.4a).
- **Games:** all 349 scripted checks pass. `tools/play_shapes.py`: 120 of 120, after it learnt colours, "destroy all" and groups with many subtypes (with the old one 92 of 93: five kinds of creature didn't fit in one hand). Attacking, tapped and untap groups it can't set up; the builder's scripts play them.
- **CI** on `dd6c2b7`: all 13 checks green, no new warning. Checker, manifest, schema and oracle are the relayed 0.3.97 files, byte for byte.
- **Ablation:** `_others` taken out fails one test by name; `otherIn` and `notKeywords` two.
- **No slowdown:** no old card's data changed; GitHub's check of all cards takes 4 minutes, as at PR 45.

## Found
No fault. One thing for the next slice: making `joined_parts._elsewhere` blind to capitals is right, but no test notices when it is taken out, because two later guards stop the same cards.

## The 50 random cards
Appa, the Vigilant; Armageddon; Atomize; Awakening; Battle Frenzy; Beregond of the Guard; Blood-Chin Rager; Bone Flute; Castle Vantress; Citywide Bust; Cleanfall; Earthblighter; Earthshaker Giant; Flame-Kin Zealot; Goblin Soothsayer; Guan Yu's 1,000-Li March; Headlong Rush; Humbler of Mortals; Hush; Jelenn Sphinx; Lathliss, Dragon Queen; Llanowar Druid; Lord of the Accursed; Loxodon Sergeant; Mire Shade; Myr Galvanizer; Nemata, Grove Guardian; Nova Cleric; Novablast Wurm; Organic Avulsion Unit; Organic Extinction; Pursue Glory; Rain of Blades; Rally; Sapling Nursery; Seer's Lantern; Seismic Stomp; Slobad, Goblin Tinkerer; Spread the Sickness; Stench of Decay; Suki, Kyoshi Captain; Terror of Mount Velus; Tezzeret's Gambit; Their Name Is Death; Tidepool Turtle; Troublesome Spirit; Virtue's Ruin; Wilderness Reclamation; Witherbloom Campus; Witness of Tomorrows.

## The next slice
No worthwhile group is left for the compiler alone: 18 cards, tried by hand on the checker. So the engine goes first, and `COMPILER-2027-01-01-modes-players.md` follows it. New: 46 cards wait for five small engine shapes (21 of them have devoid), `notes/engine-ask-small-shapes.md`; added to the engine's next ruling.

## Cost
Build $10.46 (its own counter). Review: about $8, an estimate; the next reviewer corrects it. PR 45's review came to $7.06.

## Magic scenarios to check
- Falter, then a creature with flash arrives without flying: it can't block either (611.2c). With Trumpet Blast, a creature that starts attacking later gets nothing.
- Harald looks at five cards, one an Elf, and you say no: all five go to the bottom at random.
- Courage in Crisis, and its target is gone: no proliferate (608.2b).

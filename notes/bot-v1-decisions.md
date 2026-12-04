# Bot v1: the user's decisions (2026-12-04)

Source: the user, in the supervisor chat, 2026-12-04. The bot v1 ruling (`rulings/play/`) is written from this page; it is written after Play slice 1 and the engine's player surface (0.3.32) are approved, because the bot reads `PlayerView`.

## 1. "Sensible play": a general pilot for any deck, playing like a reasonable casual player
- **Mulligan:** keep a 7-card hand with 2-5 lands; otherwise mulligan.
- **Lands:** play one every turn if it can. Play a tapped land on a turn it doesn't need the mana.
- **Mana:** don't waste it. Early turns, ramp first (mana rocks, land search). Then cast the best spells it can afford, biggest first.
- **Commander:** cast it as soon as it can. Always send it to the command zone when offered; recast it when it can pay the tax.
- **Equipment:** equip spare mana onto its best creature (the commander or an evasive one) before combat.
- **Attacking:** attack with a creature when it survives the likely blocks or the trade is good. Attack the opponent who is winning the most: the biggest board threat (total power of their creatures, their commander included if it's out), highest life breaking ties. Keep back enough blockers not to die next turn.
- **Removal and damage:** at the opponent's biggest threat; finish creatures it can kill. Never at its own things unless that's the point (e.g. Vrondiss dealing 1 damage to himself when he survives it).
- **"You may":** yes when it helps (tokens, card draw, attaching equipment); no when it hurts the bot.
- **Combat is judged by what really happens** (bushido, first strike, deathtouch, Frodo's prevention), not printed power alone.
- **Not bot v1's job:** combo decks (Vrondiss). A combo style comes later, once its pieces are supported.
- **How it is judged:** the user watches a summary or replay of a few games and says whether it looks like Magic. Machines check legality and the numbers.

## 2. Turn-capped games
A draw. Reported separately; counted in neither side's wins.

**Two tiers (user, 2026-12-04):** the **cap** (60 turns per player, below) only stops runaway games and loops. The **slow-game line is 25 turns per player:** if more than 5% of bot v1's games run past 25 turns per player, something is wrong with the bot. (This replaces the earlier "more than 5% hit the cap" check, which a 60-per-player cap would make too loose.) The summary reports, per game set, the typical game length and the slowest 5%, in turns per player, and the share of games past 25.

**The cap is 60 turns per player (user, 2026-12-04, correcting the reviewer's slice 1 cap).** The engine counts every player's turn, so Play slice 1's `--max-turns 60` stopped a four-player game after 15 turns per seat. Rule for Play's next slice: the CLI takes turns per seat (`--max-turns-per-seat 60`, default 60) and the runner stops once the engine's turn number passes 60 × seats (240 for four players). The step and log caps exist only to catch loops, so they scale by the same factor (a capped slice 1 game was about 2,770 decisions and 8,140 events over 60 engine turns), and the report says how often each cap fired. The record's `caps` states per-seat turns and the engine-turn limit. The golden files change, with that reason in the commit.

## 3. The margin (milestone 2's finish line number)
One bot v1 against three **random-2** players (§6), seats rotated, over 1,000 games: bot v1 wins at least 70% (random ≈ 25%), capped games counted as non-wins.

## 4. Bot styles (user, 2026-12-04)
Bot v1 decides by **scoring its options**. Its weights are named dials (e.g. aggression, patience with removal, commander focus, board style, whom to attack) kept in a **profile file, not in code**. Every game record names the profile and the bot version. Bot v1 ships one profile, `default`, built from the play rules in §1. Later styles (aggro, control, voltron, go-wide, combo…) are new profiles; a deck is matched to a style by measuring win rates, not by hand.

## 5. Vrondiss is a combo deck (user, 2026-12-04)
It wins through damage loops, not combat. Its pieces go **first among Vrondiss's cards in milestone 3**: Scourge of Valkas, Dragon Tempest, Wrathful Red Dragon, and indestructibility for Vrondiss (Mithril Coat, Heroic Intervention, Withstand Death). A combo profile follows once the pieces work. Note for the engine: a long optional loop of triggers must run efficiently and end the game cleanly when players die.

## Reviewer's defaults, applied unless the user says otherwise
- **Mulligan below 7:** the rule above is for 7 cards. At 6, keep with 2-4 lands; at 5 or fewer, always keep (so a bot never mulligans to nothing).
- **"Best spell"** = highest mana value it can pay; ties broken by a fixed, documented order, so a game is reproducible (Play P3).
- **"Survives the likely blocks":** computed from `PlayerView`'s derived power, toughness and keywords over the blocks the defenders could make; first version may look only one combat ahead. If that needs the engine to answer "what would this combat do" (a dry run), the ruling asks the engine for it rather than re-implementing combat rules in the bot.
- **The 70% bar is measured with seats rotated evenly** (250 games per seat) and reported with a 95% confidence range; the bar is met when the measured rate is ≥ 70%. The replay summary for the user is a short text per game (turn, who did what that mattered), produced by the runner from the log.

## 6. A second random player, random-2 (user, 2026-12-04)
random-1 never wins (Play slice 1: 0 of 1,100 games). It only casts what its floating mana already pays, so it casts about 1.4 spells per game. random-1 stays frozen as it is: it is the fuzz player and the golden/determinism baseline. **random-2** is the yardstick bot v1 is measured against: the same random table, except a cast is a candidate when the seat's pool **plus its untapped mana sources** can pay it. Once it picks such a cast, it activates mana abilities until the pool pays, then casts, with no pass in between. Its choices stay uniformly random. It needs `PlayerView` (untapped sources and what they make), so it is ruled in the bot v1 ruling, after engine 0.3.32.

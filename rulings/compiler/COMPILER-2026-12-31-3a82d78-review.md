# Compiler review: known triggers, costs and effects joined (0.3.86, PR 40)

Verdict: **approve, after one fix round.** Reviewed at `3a82d78`, fixed at `bde4087`, merged as `1912ce1`. Everything down to "The fix" describes `3a82d78`. Ruling: `COMPILER-2026-12-31-combine-known-parts.md`.

**In plain terms:** 484 of the 505 new cards are right. The other 21 look right and are compiled right, but the engine never lets you use them: an activated ability that targets by power, toughness or mana value ("{T}: Target creature with power 2 or less can't be blocked this turn") is never offered in a game. The fix for now is to leave those 21 out; the engine repair is one argument and brings them back. That makes **5012** supported cards, up from 4528.

## The fault
- **Cause, in the engine** (0.3.86 and `main` 0.3.88): `QualityMatches` in `Engine.cs` checks an activated ability's target description on `Amounts.PermanentCandidate(...)` without `full: true`, so power, toughness and mana value are unknown and nothing ever fits. Tried in a scratch copy: with `full: true` all 11 checks that failed pass, and the 13 creatures that don't fit stay refused. Triggers take another path and work.
- **Why nobody saw it:** the engine's checker passes creatures and lands without using their own activated abilities. It did stop two artifacts for this same reason, Tawnos's Wand and Whalebone Glider; the report takes those for a missing target on the checker's board.
- **All cards that share it (21):** Access Tunnel, Aysen Bureaucrats, Beacon Behemoth, Bloodthorn Taunter, Crafty Pathmage, Dwarven Nomad, Dwarven Warriors, Ephara's Warden, Errant Doomsayers, Escape Tunnel, Goblin Smuggler, Goblin Tunneler, Intrepid Hero, Kor Line-Slinger, Law-Rune Enforcer, Mosstodon, Pathmaker Initiate, Ragged Playmate, Rakeclaw Gargantuan, Sneaking Guide, Spearbreaker Behemoth. No card supported before has such an ability.

## To fix, one short round on the same branch
1. Refuse, by name and for every reader, an activated ability whose target on the battlefield has `stats`. The reason names this review; it goes when the pin has the engine repair. A test for the refusal, and one that the same target in a trigger (Subterranean Scout) stays supported.
2. Regenerate the outputs: exactly these 21 leave, 5012 stay, nothing else changes. Correct O-37 in `HANDOFF.md` for Tawnos's Wand and Whalebone Glider.

## The 50 random cards (`random.seed(40)`, names sorted)
Read against the printed text, the Wizards rulings we hold and the rules: **all 50 are compiled right; 48 also play right.** The two that don't are in the list above: Dwarven Warriors and Escape Tunnel.

Amphin Pathmage; Anaba Ancestor; Barbarian Lunatic; Battleflight Eagle; Bloodfire Dwarf; Boltwing Marauder; Briarpack Alpha; Brindle Boar; Castle Sengir; Compassionate Healer; Daru Encampment; Daybreak Charger; **Dwarven Warriors**; Elemental Masterpiece; **Escape Tunnel**; Expanded Anatomy; Fires of Yavimaya; For the Emperor!; Garrison Griffin; Heart of Ramos; Implement of Improvement; Intrepid Provisioner; Jadecraft Artisan; Lyla, Holographic Assistant; Marble Chalice; Mardu Roughrider; Marneus Calgar; Network Disruptor; Oracle's Restoration; Pious Wayfarer; Quake, Agent of S.H.I.E.L.D.; Rage Thrower; Reckless Ransacking; Rollick of Abandon; Scale of Chiss-Goria; Shocking Sharpshooter; Shrouded Shepherd; Smaug the Magnificent; Spawn of Thraxes; Spider-Man, Web-Spinner; Stormscape Apprentice; Sunscorched Desert; Tam, Observant Sequencer; Tooth of Ramos; Torch Courier; Touch of Invisibility; Trailblazer; Warden of the Eye; Weather Maker; Whitewater Naiads.

## Checked besides
- **No older card changed:** `compare_cards.py` between `main` and the head: 0 of the 4528 differ, and 0 of all cards that compiled before.
- **All 505:** cost, types, power, toughness, colour identity and text equal the card pool; the text check matches every one. I read the 284 texts with a pronoun, "may", "another", "each" or a dash, and the data of the 55 riskiest: right.
- **Played:** every kind of target and group the new cards use (80), with creatures that fit and creatures that don't, by the new `tools/play_shapes.py`. Only the fault above failed. It also shows that a group bonus leaves out creatures that arrive later (For the Emperor!).
- **The text check can fail:** one detail of each new card changed (target, controller, number, limit, order), about 3,300 changes: all noticed but the two kinds in finding 1.
- **Changed tests:** the 16 older texts that are now read were right to change; each reading follows the print.
- 64 made-up risky sentences: each ambiguous one is refused.
- CI: tests on 3.10 and 3.13 and lint are green; `corpus-line` was still running. It runs again on the fix.

## Findings that don't block (in the next ruling)
1. The text check accepts "can't block this turn" written without an end, and a discard-this-card ability written without `zone: hand`. No card has either mistake.
2. Modes of a modal spell don't reach the new reader, so "choose one" with a joined mode stays unread.
3. Three safeguards (an "if" that changes nothing; "it" when the cost names another object; "that creature" for the source) have no test that fails without them. Only Drudge Sentinel depends on them today.
4. Compiling all cards takes 56 s instead of 20 s. Fine now; the limit to watch is `corpus-line`'s 35 minutes.

## The fix (`bde4087`), checked
- **5012** of 32,502 supported, none lost from `main`; exactly the 21 above left, and no other card came or went. Precon 180/652 (Spearbreaker Behemoth is one of the 21), own 278/280, decks 303/305.
- Compiled again here: 23 cards differ from `3a82d78`, the 21 and Tawnos's Wand and Whalebone Glider, by their verdict and reason only. No card's data changed, and no card supported on `main` differs.
- The refusal looks at the finished card, whichever reader made it: its own ability, a granted one, a mode or a second face. Its tests also hold what it must leave alone: a group, a graveyard card, a cost, a spell, a trigger (Subterranean Scout).
- `tools/play_shapes.py`: all 147 checks over the 73 kinds of target and group right.
- CI green on the head (tests on 3.10 and 3.13, lint, `corpus-line` in 17 minutes of its 35); no new warnings.
- The refusal goes, with O-38 in the compiler's `HANDOFF.md`, when the pin has the engine repair.

Cost, estimates: build at least $10.15, review about $10 with the second look, fix $4.04.

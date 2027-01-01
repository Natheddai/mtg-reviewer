# Compiler review: costs of your choice, combat, end step, cast and damage triggers; engine 0.3.90 (PR 42)

Verdict: **approve.** Reviewed at `17f1e60`, merged as `c5679be`. Ruling: `COMPILER-2027-01-01-costs-and-triggers.md`.

**In plain terms:** 254 more cards, **5738** in all: 231 new and the 23 that were held back. Only Infernal Scarring is out, on purpose, until the engine is mended. Every new ability was used in a game and works. Nothing found that holds up the merge.

## The 50 random cards (`random.seed(42)`, names sorted)
Read against the printed text and the rules: **all 50 are compiled right**, and all their new abilities worked in a game.

Access Tunnel; Arms Dealer; Artificer's Assistant; Atog; Blood Rites; Bloodthorn Taunter; Bola Warrior; Cabal Archon; Claws of Gix; Combat Professor; Compulsion; Dragonlair Spider; Ebon Drake; Eidolon of Inspiration; Elvish Farmer; Ephara's Warden; Escape Tunnel; Fodder Cannon; Fogwell's Gym; Goblin Tunneler; Golgari Guildmage; Kor Line-Slinger; Krark-Clan Grunt; Lithatog; Mogg Raider; Netter en-Dal; Oblivion Crown; Oxidda Daredevil; Paladin en-Vec; Patrol Hound; Prophetic Ravings; Quagmire Druid; Ravenous Intruder; Rust Monster; Ruthless Knave; Scathing Shadelock // Venomous Words; Serra Disciple; Shefet Dunes; Skirsdag Flayer; Skirsdag Supplicant; Sphinx of the Steel Wind; Stalking Bloodsucker; Thallid Devourer; Tin Street Market; Trenching Steed; Vedalken Heretic; Voice of Duty; Voice of Truth; Whalebone Glider; Windreaper Falcon.

## Checked
- **Nothing lost or changed:** all 32,502 cards compiled at `main` and at the head: 380 differ, and of those only Infernal Scarring was supported.
- **All 254, by a reader of my own** written from the printed text: 227 costs, 51 triggers and 27 protection lines are the same in the data, in printed order. Four lines it can't read, and each different effect text (151), I read by eye: all right.
- **Really offered in a game** (the fault of PR 40): one game for each new ability, 283 in all. Costs paid with the right thing, the effect seen; 30 controls without the thing to sacrifice, where the ability must not be offered; triggers counted at the right moment and at the wrong one. **282 pass.** The last, Intruding Soulrager, asks for a Room, and the engine has no Rooms yet, so nobody can pay it: the card is right. Kept for the next review: `notes/probes-abilities/`.
- **The faster check of all cards** still checks every one: a card that fails among others runs again alone, and 55 cards do fail today. All 254 new cards, run alone, pass. On GitHub it took 3.5 minutes, was 31.5, with the same files byte for byte.
- **The five changed tests:** two in `test_adventure.py`, two in `test_copies_attackers_riot_marks.py` and the sample card. Each held a text that was unread before and is read right now ("At the beginning of your first main phase, add {R} or {G}" is a choice, {R}{G} is both). The four sit in `test_trigger_heads.py` with what they must give. No fault hidden.
- **Ablations:** end step only on your turn, the same kind of cost twice, a failure in a batch counted as a pass: each fails tests by name.
- Checker and manifest are the relayed 0.3.90 files, byte for byte.
- **CI** on the head: tests on 3.10 (27.5 minutes of 40) and 3.13, lint and `corpus-line` green, no new warnings.

## Findings, none blocks
1. **The builder searched the engine's source three times**, which the compiler's rules forbid, and said so itself. Checked: the diff uses only names that were in the card player before or that a game shows (a token's id). Nothing came over. The next ruling says where such names are found.
2. **"About 90 cards wait only on a keyword line with a landwalk" is wrong:** three cards have such a line unread (Mirri, Cat Warrior; Stalker Hag; Wrexial, the Risen Deep). Not worth a step of its own.
3. The three groups refused for now stay out: I tried "Sacrifice another", a described discard and "Exile this card from your graveyard" on the 0.3.91 checker, and it refuses all three. They are engine asks.

## The next slice
`COMPILER-2027-01-01-engine-0.3.91.md`. Tried here in a scratch copy: the pin alone loses nothing and brings 41 cards, the new target table 420 more: about 6,200.

## Cost
Build about $21 (the coordinator's estimate from token counts: the session restarted and its own counter shows $11.81), this review about $9 (an estimate). What drove the build: its context grew to about 638,000 tokens, far past the 150,000 at which a builder hands over, and every step read it again. The next ruling has a fixed stopping point after each of its three pushes.

## Magic scenarios to check
- You return Ball Lightning to the battlefield in an opponent's turn: it is sacrificed at that turn's end step.
- Nantuko Husk may sacrifice itself: you pay, and nothing is left to get +2/+2.
- Luminarch Aspirant puts its counter at your combat even when you don't attack.

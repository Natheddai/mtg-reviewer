# Compiler review: "choose one" spells and the last known parts, engine 0.3.98 (PR 47)

Verdict: **approve**. Reviewed at `63a211f`, merged as `687b78c`. Ruling: `COMPILER-2027-01-01-modes-players.md`.

**In plain terms:** 94 more cards, **7103** in all, none lost. 58 of them were read against their printed text here, and all are right. Nothing is needed from you.

## Checked
- **The list:** the 7009 cards of `main` are all still supported. All 32,502 cards compiled by both versions: 94 differ, the new ones less Hurly-Burly (the same data, now passed by the checker) plus Skemfar Avenger (read, not supported). No supported card's data changed.
- **50 random new cards** (`random.Random(47)`, names sorted), **Hurly-Burly, Magnus the Red, and every card of the ruling's second list that came in**: text, cost, types, size and data, all right. The other "choose one" cards were read at engine PR 79's review.
- **The four changed tests:** each refused a sentence that is now read and right ("1 damage to target creature and 1 damage to you"; "Other Treefolk and Forests you control have indestructible"; "another nontoken Elf or Berserker you control dies"). Each now refuses a neighbour instead ("... to its controller"; "have flying"; three subtypes). The fourth only names the new engine version. Right.
- **The words kept as rules before "When", "Whenever" or "At"** (`RULE_WORDS`): every name that stands there on any card of the pool was listed. Kept: Max speed (7 cards), Solved (5), chapter numbers, anchor words. Of those dropped, the eleven names on two or more cards, and 21 of the others, were read on a card: each is an ability word or a flavor word (207.2c-d) and its condition is in the sentence itself (Corrupted, Disappear, Infusion, Battlefront). No rule is dropped.
- **Timber Protector:** two statics, one for Treefolk and one for Forests, say what the card says: indestructible twice is indestructible once. The code allows it for that keyword alone; "get +1/+1" and "have flying" stay unread.
- **Games:** `tools/play_shapes.py` 35 of 35 on 14 shapes; Radiant Strike's target it can't set up, the builder's scripts play it.
- **CI** on `63a211f`: all checks green, no new warning. Checker, manifest, schema and oracle are the relayed 0.3.98 files.
- **Ablations:** "Solved" off the list, the keyword limit of Timber Protector, and a mode judged as a mode instead of as a spell: each fails a test by name.
- **No slowdown:** no old card's data changed.

## Found
No fault. For the next slice: the guard on "he" and "she" in `joined_parts._subject` can be taken out and no test fails (and no card of the pool changes), because a later guard stops the same sentences. Test it by itself, or drop it.

## The 50 random cards
Abrade; Active Volcano; Alley Evasion; Artful Takedown; Artistic Refusal; Battle Menu; Bloodline Culling; Buccaneer's Bravado; Cleansing Nova; Cleansing Ray; Crash and Burn; Defend the Campus; Destroy Evil; Destructive Tampering; Flash Flood; Food Coma; Fulminous Forte; Githzerai Monk; Go Forth; Granulate; Hearth Charm; Hurly-Burly; Kodama of the South Tree; Light the Way; Luke Cage, Power Man; Machine Man, Model X-51; Midnight Charm; Molten Blast; Molten Rebuke; Origin of Metalbending; Overwhelming Surge; Parch; Pawpatch Formation; Radiant Strike; Reckless Air Strike; Repel the Vile; Rip Apart; Root Out; Sarkhan's Resolve; School Daze; Selesnya Charm; Shredded Sails; Smash to Dust; Spectacular Tactics; Split Up; Take Down; Treva's Charm; Unforgiving Aim; You See a Guard Approach; You're Ambushed on the Road.

## The next slice
None for the compiler alone. The engine goes first, `ENGINE-2027-01-01-chosen-player-small-shapes.md`; the five cards left out here are in it. Then `COMPILER-2027-01-01-chosen-player.md`. New: 28 cards are read and stop only at the checker's own test board (`notes/engine-ask-small-shapes.md`, 10).

## Cost
Build $8.79 (its own counter). Review about $5 ($3.87 by its own counter just before the merge). Engine PR 79's review came to $10.71, not about $9.

## Magic scenarios to check
- Char at a creature that is gone when it resolves: nothing happens, and you take no damage either (608.2b).
- Gladiolus Amicitia enters and finds a land: the land triggers his second ability, and it can't give the bonus to Gladiolus himself.
- Timber Protector and Wrath of God: your other Treefolk stay, Timber Protector dies.

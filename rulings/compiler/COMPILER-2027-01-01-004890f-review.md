# Compiler review: return and exile what a card describes, Clue and Food, mana (PR 44)

Verdict: **approve**. Reviewed at `004890f`, merged as `1a6a057`. Ruling: `COMPILER-2027-01-01-return-exile-clue.md`.

**In plain terms:** 189 more cards, **6400** in all, none lost. I read every one of them against its printed text, and all are right. Nothing is needed from you.

## Checked
- **The list:** 6211 cards of `main` are all still supported, with the same card data. 189 are new: the ruling's 188, name for name, and Infernal Scarring.
- **The 50 random cards** (`random.seed(44)`, names sorted): all right. The other 139 were read too, by effect, cost, trigger and target: all right. Looked at hardest: whose hand ("its owner's"), "you control" and "an opponent controls", "another", "you may", color and mana value limits, and "until ~ leaves" against exile for good.
- **Played with their own cost and trigger:** 255 games on 186 cards, at the right moment and, where the trigger has one, at a wrong one. All pass. Each permanent goes to its owner's zone; what doesn't fit stays; an exile "until" ends when the source is destroyed; the Clue draws one card and the Food gives 3 life; a target that is gone gives no Clue or Food either (608.2b); mana by color and amount; the host's bonus ends with the turn. Read, not played: Chalk Outline, Curious Pair, Shepherd of the Flock.
- `tools/play_shapes.py` now plays returns and exile too: 343 of 343 checks, on creatures, an artifact, an enchantment and a land. Not in it: targets by color or by tapped and attacking, which the 255 games cover.
- **The three mended tests** still test what they were written for. `test_mana_timing`: the older reader still refuses three symbols by name, and three colors stay refused by both. `test_pattern_audit`: the condition "mana value 3 or less" must be in the data, whoever reads it. The random sample's file changes only the manifest's hash.
- **Infernal Scarring:** one creature destroyed alone draws one card. The refusal and O-40 are gone.
- **The 12 Auras** are left out rightly: the compiler reads them, the checker stops on each ("Sequence contains no elements"). They are in `HANDOFF.md` O-39, in the report by name, and an ask in `notes/more-cards-ranking-2026-12-31.md`.
- **Checker and manifest** are the relayed 0.3.94 files, byte for byte.
- **Ablations**, seven in `joined_parts.py`: five fail a test by name. Two fail none (the guard on "graveyard" and "card", and "activated only" for the host's bonus); behind both, another check refuses. Carried to the next slice.
- **No slowdown:** no supported card's data changed, so a deck plays as before; the check of all cards on GitHub takes 6 minutes, as in PR 43.
- **CI** on `004890f`: both Python versions, lint and `corpus-line` green; no new warning.

## Found
- No fault in the cards or the code. One push instead of two is right here: one full check takes 12 minutes.
- **GitHub's Python 3.10 job needed 38 of its 40 minutes** (20 to 29 at PR 43; 3.13 needs 19). This is the repo's own test time, not game speed. The next ruling splits it first.

## The 50 random cards
Agent 13, Sharon Carter; Angelic Edict; Apprentice Wizard; Ashiok's Skulker; Balshan Griffin; Bigfin Bouncer; Blockade Runner; Bog Witch; Bounce Off; Brandywine Farmer; Briar Shield; Canopy Tactician; Coastal Drake; Curious Inquiry; Darting Merfolk; Disperse; Ephemeron; Exclusion Mage; Eye of Nowhere; Fierce Witchstalker; Fleeting Image; Fortifying Provisions; Gearseeker Serpent; Gingerbread Cabin; Glimmering Angel; Gravkill; Guerrilla Gorilla; Henchbots; Hollow Scavenger // Bakery Raid; Holy Armor; Interstellar Effigy; Into Thin Air; Morphling; Neelix, Moral Support; Pelia, Immortal Innovator; Pillar of Light; Regress; Sam Kirk, Xenoanthropologist; Seal Away; Secret Passage; Sheltered by Ghosts; Shepherd of the Flock // Usher to Safety; Silkwrap; Sokka's Sword Training; Stonehands; Thraben Inspector; Undead Slayer; Utter End; Vedalken Aethermage; Vinereap Mentor.

## The next slice
`COMPILER-2027-01-01-effect-lists.md`. It waits for the engine version with two or three effects in one ability. Looked for first: what the compiler could do alone on an engine already in `relay/`. That is 23 cards, too few for a slice, so they are its second part.

## Cost
Build $9.21 (its own counter). Review: not readable from inside its session; the next reviewer adds it. Driver of the review: a new set of test games, kept in `notes/probes-abilities/returns.py.txt`.

## Magic scenarios to check
- Boomerang on a creature you stole: it goes to its owner's hand, not yours.
- Henchbots is destroyed while its ability waits: nothing is exiled.
- Bake into a Pie, and the creature is sacrificed in answer: no Food.

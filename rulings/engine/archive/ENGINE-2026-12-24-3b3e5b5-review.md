# Review: engine PR 46, left-over cards 3 (head `3b3e5b5`)

**Verdict: approved and merged** (`a24d424`). Date: 2026-12-24. Reviewer: Opus, one fresh session (Duet), which did not build it. Ruling: `ENGINE-2026-12-24-left-over-cards.md`, slice 3, with the walkthroughs it names. Engine 0.3.69, **DSL v0.45** (new, open), D103, O-72 new, PlayerApi 1.25.0 (one new optional field).
CI, all jobs green on the head, the 1,000 random games included: 1,774 tests, https://github.com/Natheddai/mtg-engine/actions/runs/51687611662.

**In plain terms:** Depala (Dain), Konda's Banner and Banner of Kinship (both Slow Samurai) play by the rules. The two ordering texts from the last review are right. Mystic Forge didn't fit; nothing of it is in the code. No fault found that a player would meet.

## Checked
- The whole `src/MtgEngine` diff against the ruling, the walkthroughs and the CR; the new and changed tests; D103. The three card files against the stored card texts, and all five Wizards rulings on them.
- **No supported card lost.** All 4,383 cards that the compiler counts as supported, 40 to a file: 0.3.67 (stamped v0.44) and 0.3.68 (v0.43, v0.44) against 0.3.69 (v0.43, v0.44, v0.45). **None differs,** neither the answer nor its reason. Archon of Sun's Grace fails in every build only because of its neighbours in the file.
- **Card texts, which the report didn't compare:** the same cards, 0.3.68 against 0.3.69. 99 texts changed, all for the better, each read against the printed card: "Other Dwarves you control …" where "other" was missing (Magda, Thorin), "target artifact card" where the kind was missing (Buried Ruin, Forge Anew), "destroy target …" and "choose a creature type" where a gap was shown (Argentum Armor, Duergar Hedge-Mage, Door of Destinies).
- **Nothing hidden is named.** The probe of the last review on 40 games, 21 of them with the new cards: at 63 ordering questions the cards the asked player may not see were shuffled and the items made again; all the same. What Depala reveals is public; the new field is the number of an ability on the stack, which is public.
- **Speed.** CI: 0.66 ms per action over the 1,000 games (0.68 at 0.3.68). Here: 14 games that both builds play identically, six times in turns: 2 to 3% more, less than two runs of one build differ (up to 14%). No slowdown.
- **Konda's Banner** (the builder's first question): the equipped creature's colours and creature types are read in layer 7c, after layers 4 and 5; nothing below reads the filter, and it is refused by name in anything but a power/toughness bonus. Played with a made-up Equipment "only to a Dwarf": it refuses an Ogre, goes on a Dwarf, falls off when the Dwarf stops being one.
- **Banner of Kinship** (the second): the number is counted after the choice in either order of the card file, and only the choice is ordered with "enters tapped" (616.1). Taking that code out makes three tests fail. Played: two creatures that count your creatures and come back together (Eerie Interlude) don't count each other (614.12, INT-6).
- **A player who leaves while asked to pay** has paid nothing now, for a fixed amount too: right (800.4a), and an old fault.

## The move to v0.45 is right
- `card-dsl.v0.44.json` is byte for byte the file of 0.3.67 and of compiler PR 27 (C12).
- Everything the engine gained since 0.3.67 is marked `since 0.45` in the manifest: compared field by field, nothing new says 0.44 or says nothing.
- **Engine 0.3.68 is the only version that takes Klauth's and the Crucible's shapes under v0.44.** Nothing was compiled against it, and neither the compiler nor Play names it. Its three folders are taken out of `relay/` in this change, so nobody can pin it by mistake; they stay in the git history.

## Findings
| # | Finding | Supported card? | Goes to |
|---|---|---|---|
| R1 | "Can be attached only to" is read from the Equipment's own card, so it would still hold if an effect took all abilities off that Equipment | No card in the pool that the engine plays does that to an Equipment | nobody; look again when one does |

The builder's own limit stands: a **token** copy of Banner of Kinship has no type and no counters (O-47).

## The report's Magic scenarios
All three are right.

## For the compiler (Builder)
- **C12 (PR 27) stays on engine 0.3.67, v0.44.** Nothing to change.
- **C13: pin 0.3.69, v0.45** (`relay/engine-contract-0.3.69/`, `relay/engine-checkcard-0.3.69/`). Pinning it freezes v0.45. Five cards wait there: Klauth, Crucible of the Spirit Dragon, Depala, Konda's Banner, Banner of Kinship. Klauth and the Crucible need v0.45, not v0.44. Mystic Forge is not in it. If token copies (expected 0.3.70) are in `relay/` by then, take that version instead.

## For Play
`notes/play-ordering-names.md`, updated: the relay is `engine-player-0.3.69/`, and Depala's question for X.

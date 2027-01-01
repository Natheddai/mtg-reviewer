# Compiler ruling: engine 0.3.91, one effect on any permanent a card describes

Date: 2027-01-01 · **Builder model: Sonnet. Reviewer model: Sonnet.** One slice, build and review together under $25.
Advances: ROADMAP "Later" 1. No walkthrough. `CHECKLIST.md` applies. Review before it: `COMPILER-2027-01-01-17f1e60-review.md`.

**In plain terms:** "Destroy target nonblack creature", "Untap target land", "Return target creature to its owner's hand": the engine now takes these from any kind of ability, and the compiler reads them already. Moving to that engine brings about 460 cards, near 6,200 in all. What could go wrong: a target read too wide or too narrow. Three cards are known to be, and are mended first. Nothing is needed from you.

**Hard limits (user, 2026-12-31):** no supported card is lost, games get no slower, bugs the user reports come first. A wrong card is worse than a missing one (C4).

## Keep the session small (the last one reached 638,000 tokens; it cost more than the work)
- Three commits, in the order below. **Push after each** (prepush first).
- **Stopping point:** 150,000 tokens of context, which is about **50 tool calls** (`get_session` shows 0 while you work, so count calls). Past that, at the next push: write what is left in `HANDOFF.md`, push, open the pull request as a draft if it isn't open, report, stop. A fresh session goes on. Don't "just finish" the next section.
- No command prints more than 60 lines or 200 characters a line. All cards, tests and prepush: last lines only.
- **Never search the engine's source** (the last builder did, three times). What a script needs is in `tools/card-play/Player.cs`; `CARD_PLAY_LOG=1` prints the game's events with every name, tokens are `<card id>::token::0`.

## 1. First commit: a "with ..." that belongs to the last kind only
"Destroy target artifact, enchantment, or creature **with flying**" (Airship Crash, Broken Wings, Return to the Earth): today's data asks for flying of all three. Wanted:
`"anyOf": [{"of":"permanent","types":["Artifact"]}, {"of":"permanent","types":["Enchantment"]}, {"of":"permanent","types":["Creature"],"anyKeywords":["flying"]}]`
- **Make Your Move** ("or creature with power 4 or greater") is refused by name: the engine takes no power inside a member yet.
- "Creature or planeswalker with mana value 3 or less" stays one description: both have a mana value.
- **The text check must see it:** flying, or power, on all kinds is a mismatch. Test both directions.
- No card supported today has this wording (all 5,779 searched).

## 2. Second commit: the pin
- Vendor contract and checker of 0.3.91 from `relay/`; stamp 0.50. If 0.3.92 has both folders there when you start, take it: it should carry the repair for Infernal Scarring. Then O-40 and its refusal go, and a script with one "destroy target creature" proves it. Tried here: the pin alone loses nothing and brings **41** cards (the checker got better).
- **Port the new table:** `v06.describedTargets`. The reference is `oracle/ManifestOracle.cs.txt` in the contract: 43 new lines against 0.3.90 (`diff` the two relay folders, read only that), marked D127. A module of its own. An older rule that takes the shape still takes it.
- **The proof of the port:** `notes/engine-0.3.91-cards-2027-01-01.tsv` has the 464 names, tried on the raw checker. `pin alone` (41), `table` (417) and `mend first` (3) come in; `stays out` (3) don't: Make Your Move, Infernal Scarring (O-40) and Mists of Littjara ("enchant creature or Vehicle"). Name every difference, both ways.
- O-37 and O-39 shrink: 20 right cards stop at the checker instead of 53.

## 3. Third commit: scripts
One card for each, in `tools/card-play/scripts.json`, with a permanent that fits and one that differs in that single point:
- a colour, "non" a colour (a colourless one is nonblack), tapped, attacking, a token, without flying, a subtype of a land, "artifact, enchantment or creature with flying" on a plain artifact and on a creature that doesn't fly;
- each effect in a place that is new for it: untap, return to hand, exile, and exile until the source leaves (610.3: source gone first, nothing is exiled); counters on the source itself; "you may" in a trigger, both answers;
- a target that no longer fits at resolution: nothing happens (608.2b).

## Not in this slice
"Sacrifice another ..." (173 cards), "Exile this card from your graveyard" (82) and "Discard a creature card" (38): all tried on the 0.3.91 checker, all refused, so they are engine asks (`notes/more-cards-ranking-2026-12-31.md`).

## Done when
At least 6,150 cards supported (say why if not), none lost, scripts pass and can fail, CI green. Report with counts what still waits on the engine. The reviewer reads 50 random new cards (seed: the pull request's number) and plays them: `notes/probes-abilities/`, `notes/probes-described-targets/`, `tools/play_shapes.py` (it skips the new words: say so).

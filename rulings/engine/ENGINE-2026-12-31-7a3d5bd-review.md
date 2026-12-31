# Engine review: player-facing facts (0.3.87, PR 68)

Verdict: approve. Head `7a3d5bd` (code `951ebda`), merged as `6c84afd`. Ruling: `ENGINE-2026-12-31-player-facing-facts.md`.

## Checked
- CI green on the head (suite, surface, four game shards, dist-check, lint); no new warnings.
- The `src` diff and the new tests, read whole.
- **Hidden information:** `NoTargets` goes only to the seat that is asked; a trigger's line is worded for each seat, with "a hidden card" where that seat may not know it; `PublicChoices` tells only the kinds it lists, so discards, searches, scries and looks at a library stay out.
- **Offers and legality:** the "as if there were no shroud, hexproof or protection" reading is set in one place and cleared in a `finally`; nothing that decides an offer runs with it. With the clearing taken out, both `NoTargetTests` fail by name.
- **Same games, same speed:** seeds 0 to 11 on 0.3.86 and 0.3.87 give the same record apart from its time; 17.9 and 17.7 s old, 19.6 and 17.6 s new, the new per-step check included. I didn't repeat the builder's comparison of the 4,527 cards or of the logs.
- **The four changed tests:** right to change. Two (the monarch, Yojimbo) now ask for the exact sentence, more than before. Two are the preview's lists of fields and log readers, which exist to make a builder name each new one; the new entries read public facts only.
- My own probe: every shape and deck card with a target, on an empty board and against shroud and hexproof; every line, prompt, reason and choice of 30 random games. No "(watcher)", "ETB" or other trigger name. 182 choices read as they were made all name their card.
- `dist/` player and checker folders: every SHA256 matches.

**Mana colour inside a payment isn't told:** accepted. Part 3 is about choices made while something resolves; this mana is spent at once.

## To fix, none blocks (older texts marked o)
They come with the next engine slice (`ENGINE-2026-12-31-identical-tokens.md`). None changes a game.
1. (o) **Brave the Elements and Feat of Resistance say "protection from @chosen:color".** Say "protection from the chosen color"; `CardTextCoverageTests.Gap` also refuses "@". Part 1 asked for no internal word in any text: this is the one left.
2. **"in your graveyard" for a card that targets any graveyard** (Return to Nature: "There is no artifact, enchantment, or card in your graveyard to target."). Say "in a graveyard", or whose, from the selector.
3. **Dáin Ironfoot's "when you do" asks "Choose the target for Dáin Ironfoot."** with no reason, though the stack line has one. Use the stack line where `TriggerTargetSentence` has nothing.
4. Names said twice: "Choose the target for Summon: Yojimbo: Summon: Yojimbo entered. I …". Leave the name out in front when the line begins with it.
5. "There is no spell or ability on the stack that has a target to target." (Wyll's Reversal).
6. (o) Dragonhawk's end step trigger shows its whole card, cost and types included. The sentence alone.
7. By reading, no card in the pool: a spell that must choose two modes with only one possible would name a legal target as "protected". List only what the reading adds.
8. The list of choices read again later says "a card" once the source's player has left. Name it from the log.

## For Play
- The test "the 'you may' rows match the engine's sentences" (bot-v1 §9.22) fails on 0.3.87 until the rows match by card: `OptionalEffectRequest.Description` is now the trigger's sentence. The answers stay the same.
- What to show: `docs/PLAYER_API.md` §4zf.

## Next ruling
Identical tokens: still right. Two facts updated there: the choices are read from the log, not kept in the state; the new fields to recheck are `Chosen` and `ChosenBy` on a continuous effect.

## Magic scenarios to check
The report's three (Soulcleaver, Frodo with Lightning Greaves, Brave the Elements) behave as written.

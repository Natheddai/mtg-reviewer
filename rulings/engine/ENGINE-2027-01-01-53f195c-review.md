# Engine review: what resolving the top of the stack does, and faster bots (0.3.95, PR 76)

Verdict: approve. Head `53f195c` (code `236e2ca`; after it only documents and `dist/`), merged as `bf3f8ba`. Ruling: `ENGINE-2027-01-01-stack-preview.md`, all of it. New: D131, `PlayerApi` 1.44.0 (`PlayerSeat.PreviewStack`), the command `stack-preview-games`. No schema change, no new request.

**In plain terms:** the screen can now ask how many identical triggers wait and what happens if they all resolve, and the engine says "certain" only when it is. I tried to catch it out in 35,000 previews with real cards and couldn't. Bots try about three times as many lines a second. Nothing is needed from you.

## Checked
- CI is green on the pushed head: suite, surface, the 1,000 games in four shards, dist-check, lint; no new warnings. The game jobs took 1:49 to 2:46 minutes (0.3.94: 2:33 to 3:22). `dist/`: every SHA256 matches.
- The whole `src` diff, and the code the preview leans on: the sandbox, what it hides, the questions, the log's readers.
- **With cards drawn from all 6,211 supported ones** (`notes/probes-stack-preview/Probe76.cs.txt`; the suite's own games know only the engine's test cards). Each preview called complete was compared with a copy of the real game played on by passing. 35,008 previews, 24,319 complete, 3,808 of several items:
  - random games, two to four players, any card, every seat asking;
  - **every artifact, creature and enchantment with a triggered ability** (Auras aside), several copies, creatures entering and dying together, players at 1 to 4 life: 612 boards, up to 16 items on the stack;
  - the cards that replace, double or discard, and the 26 that look at hidden cards or use chance, more often.
  - One difference, finding 1. No exception, and the debug checks were on.
- **Nothing hidden:** 16,979 of them asked again with every hidden card swapped for a random other one: the same answer, reasons and numbers included. Hand and library sizes are public.
- **The real game** was the same object, log, question and state hash after each (I24), its random numbers included.
- **Do the probes notice?** With the two guards against hidden cards taken out, 112 wrong answers in 1,366 (Omnispell Adept, Maelstrom Archangel, Mosswort Bridge: "complete", and the game asks); with the blanks taken out too, a leak (Green Sun's Twilight). Only the sandbox's "left out" notes would name these, and `ReadsHidden` covers every place such an effect stands in a card today (probe A).
- **The speed repair.** Both conditions come about by a zone change only, which makes a new id; ids never go back (states are only built on); a state set by hand starts unchecked. The old full walk stands beside it in CI and ran in all my games. Seeds 300 to 419: the same logs as 0.3.94. An answer on four threads: 9.0 µs, 27.8 before; the same digests.
- **No card lost, no slowdown:** card language, loader and checker differ by the version number only. 1,000 triggers: 182 ms.

## The builder's three questions
1. Nothing is called the same that isn't; what a resolution reads of its cause stands in the item. Even if it were, the numbers come from resolving each item. 2. No other kind found, see above. 3. Right: "not certain" with the numbers given is what Play needs to stop there.

## Findings, none blocks
1. **A card that turns over isn't told.** Path of Mettle becomes Metzali and the preview is complete with nothing gained or lost. No number is wrong, but `PLAYER_API.md` §4zj should list it among what isn't told, with a permanent that becomes a copy. First commit of the next slice.

## For Play
`PLAYER_API.md` §4zj. Show `Reasons` as they are; the numbers stand for `Resolved` items. Identical damage triggers of different sources are separate runs: after one run, ask again.

## The next slices
Counted again on the 892 cards the compiler reads and the engine refuses (compiler `b953fa1`, manifest 0.3.95). Two or three effects in one ability: 395 cards, and for 247 of them each effect works alone already. The rest of group 3, one effect in a new shape: 382, in many kinds. So lists go first: `ENGINE-2027-01-01-effect-lists.md`, up to 349 cards. Then the rest of group 3; its parts are in the ranking note.

## Cost
Build $11.37 (its own counter); this review's figure is added by the coordinator from its counter.

## Magic scenarios to check
None of ours changed a rule. The report's three behave as written.

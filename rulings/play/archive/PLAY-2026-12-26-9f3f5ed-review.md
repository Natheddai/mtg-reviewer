# Review: play 0.10.0 (mtg-play PR 26, head `9f3f5ed`, merge `ecb952a`). Approved

Ruling `PLAY-2026-12-26-finish-303.md`. Model Sonnet, as named. One fix round in the same builder session.

## Found and fixed
- At `afaa2d8` a real tab discard still lost the game: Chromium fires `pagehide` (hidden) on a discard, which the page reported as a close. The builder's test crashed the tab instead and passed. Fixed at `9f3f5ed`: only a close says goodbye, and the check really discards (`chrome.tabs.discard`).

## Checked
- `engine/0.3.83` and `decks/` are byte-identical to relay `engine-player-0.3.83/` and `compiler-decks-af253b9/`.
- Headless Chromium, limit 10 s: a discarded tab keeps the game; closing it afterwards, or closing a visible tab, stops the program in about 9 s.
- Seed 13079 (bot-v1 vs 3 random-2) ends with a win, 0 replay failures, about 14 s.
- CI at `9f3f5ed` green on Windows and Linux. Windows: the tab was really discarded and the game survived; the closed window stopped the program; 0.5.0 to 0.9.0 replaced.
- Finish line, seeds 14000-14999 (at `afaa2d8`; bots unchanged since): 1000 games won, 0 replay failures; the finish check passes.

## The stall
Not a freeze. It is the computer player thinking about combat on a very large board. 40 games with 30 Lorehold Archivists: worst 58.6 s (declaring blockers), 3 moves over 30 s. 100 games with the real decks: worst 15.7 s. All games ended. Listed in "Known problems" and as O-33.

## Carried
- O-33: the page check's 30 s no-answer limit can fail on such a move (one `play (rest)` failure at `9f3f5ed`; the re-run passed).
- No machine checked: SmartScreen, unzipping in Explorer, a PC without Edge, the look on screen, Edge's own memory saver, PC sleep.

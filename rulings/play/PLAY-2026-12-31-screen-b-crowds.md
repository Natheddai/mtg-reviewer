# Play ruling: screen B, crowded boards and your hand

Date: 2026-12-31 · **Builder model: Sonnet. Reviewer model: Sonnet.** One build session and one review session. No walkthrough.
Advances: ROADMAP "New game screen", slice B.

**In plain terms:** many identical tokens become one pile you can attack with by typing a number, you can sort your hand, and you can skip to your next turn. Cost: one build and one review. Nothing is needed from you until the link arrives.

## Start when
`PLAY-2026-12-31-fixes-engine-and-replay.md` has merged (it has: play 0.13.0, engine 0.3.87). Ask the coordinator for newer bug reports first.

## First: re-pin to the engine
The newest `relay/engine-player-*` (0.3.88 or later); decks unchanged. 0.3.88 (`ENGINE-2026-12-31-3af63e4-review.md`):
- 1,000 to 3,000 identical tokens at a normal pace.
- An attack declaration may be refused that was accepted before (R-13): the page says why and keeps the player's picks usable; each agent sends `Suggested` then, with a new version.
- Brave the Elements and Feat of Resistance no longer print "@chosen:color" on the card face; a test checks no card text the page shows holds "@".

## Build (mtg-play `docs/SCREEN.md`, "Layout" and "Controls")
1. **Token piles.** Tokens stack with a count only when everything the view says about them is equal (tapped, counters, attachments, just arrived, damage, keywords, attacking, blocking and the rest). A pile of 100 or more stands out as in picture 2. Clicking a pile lets the player choose how many of it a question takes (attack, block, sacrifice, target).
2. **Attacking by number:** for a pile, a number box per opponent (and planeswalker) and "All". The page only builds the same answer as clicking each token.
3. **Hand sorting:** Type (default; cheapest first within each), Cost (lands first), Custom (drag; new cards go right). Remembered. Order on screen only; the game is unchanged.
4. **Skip until my turn**, cancellable from the screen. It only ever passes. It stops for: any question other than a plain priority pass (blocks, discards, choices); a spell or ability on the stack that targets the player or their permanent; and, until the engine says which effects are board-wide (slice C), any opponent's spell or ability with no target. Attacks on the player stop it at blocks.

## Done when
- A test state with 1,000 identical tokens shows one pile; all 1,000 attack in at most three clicks; the answer is accepted. A tapped, a countered and an equipped token each stack apart.
- A game test builds a large token board through the engine and records the time to declare the attack and to take the next action. Over 2 seconds is reported with the number, split into engine time and Play's own time.
- A test for each stop reason of Skip, and one that it never sends anything but Pass.
- Screen A's check still passes; `verify` on real Windows 0 faults; CI green; the report gives the download link.

## From the fixes review (`PLAY-2026-12-31-4c3bd6b-review.md`)
- A colour chosen as a permanent entered reads as a word, not a letter, wherever the page shows it.

## Readings for the user
None.

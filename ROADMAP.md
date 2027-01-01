# Roadmap

Approved by the user 2026-11-29; milestones 4 and 5 set by the user 2026-12-27. The old text, with each milestone's history, is `notes/archive/ROADMAP-2026-12-27.md`.

**In plain terms:** a game of Commander you and your friends can play against bots, in steps with a finish line each. **Bugs you or your friends report come before everything.**

## Milestones
| # | Milestone | Finish line | State |
|---:|---|---|---|
| 1 | Commander basics (CR 903) and the four commanders | all four supported; seeded 4-player game from the four lists in CI | Done 2026-12-04 |
| 2 | Bot v1 and headless runner | 1,000 seeded 4-player games with no stall, every replay matching; bot wins ≥ 70% of 1,000 against three random-2; ≤ 5% of games past 25 turns per player | Done (929/1000) |
| 3 | The user's decks play, against bots in a browser page | deck lines 303/305; four-deck games run to the end; a full game against three bots; Mountain Stronghold and Cathedral of Serra play as basic lands and are listed as known problems | Done 2026-12-27 (user) |
| 4 | **Housework** (open) | a new thread reads at most half as much before starting; slices cost less with no loss of accuracy; CI warnings fixed or written down (done 12-26); reading size, test times and slice cost recorded before and after (`notes/slice-costs.md`) | Slice 1: documents, merged. Slice 2: tests, merged. **Cost goal open** (user, 2026-12-28) until three slices per builder (engine, compiler, play) have merged after the housework; then compare with `notes/slice-costs.md`. **Git history** (user, 2026-12-28): the goal is no email, name, address or other identifying detail in any repo's files or commits. It is the last cleanup step: leave history alone until the user has made a fresh zip backup and said go. They expect to delete the repos and create new ones |
| 5 | **Ready for friends** | the planned work is in (playtest findings, new game screen, huge numbers, card art), the user has tested it, then friends get **one version**, none earlier (user, 2026-12-31). The user gets a Windows build to try after each Play slice. Builds are self-contained Windows folders: unzip, double-click, nothing to install (user, 2026-12-23), with a bug report that saves seed and log | May start while milestone 4 stays open (user, 2026-12-28) |

## Huge numbers (user, 2026-12-31)
Numbers never flip is done (engine 0.3.86). Then these, one slice each, before "Later", in the order under "New game screen"; slice 2 is built by Duet beside the Play slices and does not wait for the screen (user, 2026-12-31). No token limit. Rulings are written when each comes up.

| # | Slice | Who | Done when, in short |
|---:|---|---|---|
| 1 | Short numbers on screen | Play, Sonnet; **built in screen A** | large numbers shortened, exact on hover |
| 2 | Identical tokens as one group inside the engine | Duet, Opus, walkthrough (`rulings/engine/ENGINE-2026-12-31-identical-tokens.md`) | 1,000 tokens with no noticeable waiting; a token that differs leaves the group |
| 3 | Identical triggers grouped, "Resolve all" (first re-pin to slice 2) | Play, Sonnet; an engine slice before it only if the view lacks a fact | stops when someone responds or a choice comes up (603.3b order still asked); pop-up as in the screen spec, its end result from an engine preview (`rulings/engine/ENGINE-2027-01-01-stack-preview.md`) |
| 4 | Repeat a loop N times | Duet then Play, Opus for the engine, walkthrough | opponents can still interrupt and shorten it (CR 733.2) |

## New game screen (user, 2026-12-31)
Spec and pictures: mtg-play `docs/SCREEN.md`. Play order (user, 2027-01-01): screen A; the fixes slice (`rulings/play/PLAY-2026-12-31-fixes-engine-and-replay.md`); screen B; screen C; the card picker and the creature type picker; play speed; card art; huge numbers 3 (once Duet's stack preview is relayed; card art was not kept waiting for it); Hard (its section below); huge numbers 4; last, the release (`rulings/play/PLAY-2026-12-31-friends-release.md`). Duet's engine slices run beside these. Bugs the user reports still come first. One Play slice at a time where they touch the same files; never two engine slices.

| # | Slice | Who | Owns |
|---:|---|---|---|
| A | `rulings/play/PLAY-2026-12-31-screen-a-table.md` | Play, Sonnet | the new table and plain cards, symbols, Large text, short numbers, the size and overlap targets |
| B | `rulings/play/PLAY-2026-12-31-screen-b-crowds.md` | Play, Sonnet | token piles, attacking by number, hand sorting, Skip until my turn |
| E | `rulings/engine/ENGINE-2026-12-31-screen-facts.md` | Duet, Sonnet; Opus if a walkthrough area is touched | for every player, public facts only: what mana each permanent can make; floating mana; how much mana a player could still make, by colour; whether a spell or ability on the stack would affect all of a player's creatures or permanents |
| C | `rulings/play/PLAY-2027-01-01-screen-c-lands-and-mana.md` | Play, Sonnet | land piles by mana made, tapped-land piles, mana rocks and Treasures beside lands, the mana displays, the "In effect now" panel, exact stopping for board-wide effects |
| Cards | The user's message of 2027-01-01 is the ruling (below) | Play, Sonnet | choosing from revealed, searched or graveyard cards: real cards, the rule in plain words, a slot per kind, no pick dropped unseen |
| Pick | The user's message of 2027-01-01 is the ruling (below) | Play, Sonnet | choosing a creature type: likely types as large buttons with counts, type-to-search, "Show all types"; the same search for other long lists; with it, small screen fixes |
| Speed | `rulings/play/PLAY-2027-01-01-play-speed.md` | Play, Sonnet | Instant, Fast, Normal, Slow, Step and Pause; each bot move shown |
| Art | Card art download (after A) | Play, Sonnet | the P7 exception: button, confirmation, download from Scryfall, art on cards |

Card picker, done when: a test for Green Sun's Twilight takes a creature and a land together onto the battlefield, and no pick is ever dropped without the screen showing it. The log says which cards went where (user, 2027-01-01).

Type picker, done when: with each of the four decks, the deck's most common creature type is one of the first buttons, and any other type takes a few letters and Enter. Every type stays legal, nothing is picked for the user, nothing hidden is used or shown (user, 2027-01-01).

Owned once elsewhere: what players chose (the engine facts slice and the fixes slice give the log and card text; C only adds the panel); token speed (huge numbers 2; B only draws the pile and sends the attack); "Resolve all" and its "always for this card" box (huge numbers 3).

## Hard bot and Deck Lab bot (user, 2027-01-01; beside milestone 5)
Hard is built straight after card art, ahead of the friends' release (user, 2027-01-01: don't worry about the friends' version).

| Bot | What it is |
|---|---|
| **Normal** | today's bot (bot-v1 1.11.0, `default@1.11.0`), **frozen** as the baseline: its decisions don't change. A re-pin may only teach it to answer a new kind of question, as plainly as possible, with a new version number. Its faults are fixed in Hard, not here |
| **Hard** | clearly stronger, for players: looks ahead (what opponents can do on their next turn), chooses all its attackers together, holds back when an attack gains nothing |
| **Deck Lab** | Hard with much more thinking; plays every seat in Deck Lab games |

**Done when**
- One Hard bot against three Normal wins **at least 50%** of 1,000 seeded four-deck games (an even share is 25%), each deck in the Hard seat 250 times (`--rotate-agents`). The seeds are ones never used while building it, named in its ruling beforehand.
- Hard answers quickly enough that the user doesn't notice waiting. Proposed measure: typically under 1 second, never over 3, on the user's PC.
- One Deck Lab bot against three Hard wins more than an even share by more than luck (low end of the 95% range above 25%), each deck equally.
- **The user's case** (0.14.0, seed 119499951, turn 18): Dain attacked the user's untapped 1/3 with a 2/2 for no gain and left itself open to an 8/7 and a 6/5. Hard, in Dain's place, keeps the 2/2 home. A seed alone doesn't replay a human game (O-14): use the user's bug report if there is one, else build the position by hand.

**Hard limits**
- No bot sees hidden cards. It may only guess from public information; it isn't given opponents' deck lists.
- Nothing per card or per deck in Hard or Deck Lab. Normal keeps the card table it has.
- The same seed gives the same game: thinking is limited by a number of tries, never by a clock, and the number of processor cores doesn't change a move.

**Order**
| Step | What | Who |
|---:|---|---|
| 1 | A bot can try moves and play ahead on a copy of the game, hidden cards replaced by guesses (`rulings/engine/ENGINE-2027-01-01-play-ahead.md`) | Duet, Opus: after repeating loops (done) and **before more new mechanics** |
| 2 | Hard, with the Normal/Hard choice on the start screen. Its ruling says what cards the guesses are drawn from, never the game's own deck files | Play, straight after card art; if step 1 isn't in a relayed engine by then, Play goes on with other work |
| 3 | Deck Lab bot | Play, after Hard; used by "Later" 2 |

The 1,000-game runs take many hours: once per bot version, in parts, not on every change.

## Later (not planned; the user's order of 2026-12-25)
1. **More cards**: **started 2026-12-31 at Duet, beside milestone 5** (user). The Hard bot's engine piece goes ahead of further new mechanics (user, 2027-01-01). Split of big files and a card-schema review for duplicates come first (user, 2026-12-23; the review takes the schema version gaps, mutation coverage and engine D93's whole-shape patterns). Then mechanic buckets first (the ~60 blocks of `notes/universal-build-order.md`): the 11 precons in `data/decks-precon/` no longer go ahead of them (user, 2026-12-31). Then everything else, banding (702.22) included. Engine follow-ups held for after milestone 3: modal triggered abilities (603.3c, about 230 cards) and X on a permanent used by its own entry (107.3m, 142 cards; the better one first), in `rulings/engine/archive/ENGINE-2026-12-24-{modes-cast-choices,x-costs}.md`. Compiler long-tail order: mechanic buckets first, no precon priority (user, 2026-12-31). No compiler slice in this project until Jan 8 (2027).
2. **Deck Lab:** thousands of opening hands and solo games for a deck (colours by turn 3, how fast it wins unopposed). Games between bots are played by the Deck Lab bot (above).
3. **Deck building:** upgrade or build from a commander to a chosen strength, using Deck Lab. Deck data: win rate with a confidence range, per-card numbers, a one-card A/B swap, from one command.
4. **Bot personalities and a precon gauntlet.**
5. **Online play with friends.** Goal: the user and up to three friends in one game over the internet; the user hosts, friends join in a browser with nothing to install, bots fill seats. Hard limits: nobody sees another's hidden cards; strangers can't join; no public server to run or pay for. Until then, build nothing in `mtg-play` that makes a second human seat harder.
6. **Cube or draft.**
7. **A Commander game in the style of Shandalar.**

No fixed place yet: testing the user's own custom cards.

## Open structural pieces (take when a card needs them)
| Piece | Ref |
|---|---|
| Token copies keep "enters with" replacements (707.5) | R-4 |
| Scenario files (set up a position by card names) | R-8 |
| Deck legality checked on load (903.5) once decks other than the four are loaded | Second Opinion 2026-12-04 |

## Ordering rule
The current milestone's finish line first; within it, structural pieces before card-by-card work, then block frequency, deck cards breaking ties. Every ruling names the item it advances; one that advances none says why in a line.

## Reviews
One review per pull request (START §3). At a milestone's end, one page for the user: did the finish line pass by the machine numbers, what took longer than expected, what changes next; the user approves.

## Where things live
`mtg-engine` rules (C#); `mtg-compiler` card text to card data (Python); `mtg-play` bots, runner and interface (C#; a local browser page on `127.0.0.1` that runs on Windows), using the engine only as the binary relayed in `relay/`.

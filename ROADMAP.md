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
| 3 | Identical triggers grouped, "Resolve all" (first re-pin to slice 2) | Play, Sonnet; an engine slice before it only if the view lacks a fact | stops when someone responds or a choice comes up (603.3b order still asked); pop-up as in the screen spec, its end result from an engine preview |
| 4 | Repeat a loop N times | Duet then Play, Opus for the engine, walkthrough | opponents can still interrupt and shorten it (CR 733.2) |

## New game screen (user, 2026-12-31)
Spec and pictures: mtg-play `docs/SCREEN.md`. Play order (user, 2026-12-31): screen A; the fixes slice (`rulings/play/PLAY-2026-12-31-fixes-engine-and-replay.md`, after Duet's player-facing facts merge); screen B; screen C (after Duet's screen facts); huge numbers 3; card art; huge numbers 4; last, the release (`rulings/play/PLAY-2026-12-31-friends-release.md`). Huge numbers 2 and the screen facts run at Duet meanwhile. Bugs the user reports still come first. One Play slice at a time; never two engine slices.

| # | Slice | Who | Owns |
|---:|---|---|---|
| A | `rulings/play/PLAY-2026-12-31-screen-a-table.md` | Play, Sonnet | the new table and plain cards, symbols, Large text, short numbers, the size and overlap targets |
| B | `rulings/play/PLAY-2026-12-31-screen-b-crowds.md` | Play, Sonnet | token piles, attacking by number, hand sorting, Skip until my turn |
| E | `rulings/engine/ENGINE-2026-12-31-screen-facts.md` | Duet, Sonnet; Opus if a walkthrough area is touched | for every player, public facts only: what mana each permanent can make; floating mana; how much mana a player could still make, by colour; whether a spell or ability on the stack would affect all of a player's creatures or permanents |
| C | `rulings/play/PLAY-2027-01-01-screen-c-lands-and-mana.md` | Play, Sonnet | land piles by mana made, tapped-land piles, mana rocks and Treasures beside lands, the mana displays, the "In effect now" panel, exact stopping for board-wide effects |
| Art | Card art download (after A) | Play, Sonnet | the P7 exception: button, confirmation, download from Scryfall, art on cards |

Owned once elsewhere: what players chose (the engine facts slice and the fixes slice give the log and card text; C only adds the panel); token speed (huge numbers 2; B only draws the pile and sends the attack); "Resolve all" and its "always for this card" box (huge numbers 3).

## Later (not planned; the user's order of 2026-12-25)
1. **More cards**: **started 2026-12-31 at Duet, beside milestone 5** (user). Split of big files and a card-schema review for duplicates come first (user, 2026-12-23; the review takes the schema version gaps, mutation coverage and engine D93's whole-shape patterns). Then mechanic buckets first (the ~60 blocks of `notes/universal-build-order.md`): the 11 precons in `data/decks-precon/` no longer go ahead of them (user, 2026-12-31). Then everything else, banding (702.22) included. Engine follow-ups held for after milestone 3: modal triggered abilities (603.3c, about 230 cards) and X on a permanent used by its own entry (107.3m, 142 cards; the better one first), in `rulings/engine/archive/ENGINE-2026-12-24-{modes-cast-choices,x-costs}.md`. Compiler long-tail order: mechanic buckets first, no precon priority (user, 2026-12-31). No compiler slice in this project until Jan 8 (2027).
2. **Deck Lab:** thousands of opening hands and solo games for a deck (colours by turn 3, how fast it wins unopposed).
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

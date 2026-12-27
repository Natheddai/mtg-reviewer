# Roadmap

**Approved by the user, 2026-11-29; milestone 1 closed and milestone 2 started 2026-12-04.** Replaced each milestone review, not appended.

Source: Second Opinion proposal `Natheddai/mtg-management` `proposals/2026-11-28-plan-structure.md`; milestones 1–4 firm, 5–7 provisional (user, 2026-11-28). The charter (what the project is for) is the goal paragraph of `REVIEWER_STATUS.md`.

**In plain terms:** this page lists the four steps to a game you can play against three bots, each with a finish line a machine can check. Every ruling names the step it moves forward. When a step's finish line passes, a one-page review asks what took longer than expected and what comes next, and you approve it. Steps 5–7 are only the direction; they are re-planned when step 4 is done. What's needed from you: the milestone reviews, and from milestone 4, playing the games.

## Firm milestones (in order)
| # | Milestone | Finish line (machine-checkable) | Status |
|---:|---|---|---|
| 1 | **Commander basics** (CR 903) and **the four commanders** | Dáin, Frodo, Vrondiss and Konda are each fully supported · a 4-player game runs from the four decklists, with every still-unsupported card replaced by a basic land of its commander's colours · the 903 tests pass in CI | **Done** (engine `f6a4b8c`, compiler `cb453d1`; review `notes/milestone-1-review.md`, approved by the user 2026-12-04) |
| 2 | **Bot v1 + headless game runner.** The bot answers the engine's existing decision requests with legal, sensible choices; the runner plays N seeded 4-player games and writes one record per game from the log | 1,000 seeded 4-player games finish with no stall or crash, and every replay matches · bot v1 wins ≥ 70% of 1,000 games against three **random-2** players (corrected 2026-12-05 from random-1: the user's 2026-12-04 decision, `notes/bot-v1-decisions.md` §6), seats rotated, capped games counted as non-wins (user, 2026-12-04) · ≤ 5% of bot v1's games run past 25 turns per player (the slow-game line; the cap is 60 per player, notes §2) · the user watches a few game summaries and says they look like Magic · games/sec is reported in CI (closes R-1) | **Running** (started 2026-12-04, user): repo `Natheddai/mtg-play`, builder "Play". Done: runner, records, replay check, random-1, random-2, the engine's player surface, bot v1 step 1 (rules and scoring: `notes/bot-v1-decisions.md`). **Order from 2026-12-17 (user, Second Opinion):** after card batch 3's compiler half, the engine combat preview (PlayerApi 1.5.0, Opus), then bot v1 step 2 in one PR with Play part B (re-pin to the preview's engine; Sonnet), then card batches 4–6. Play re-pins only by START §10.4 |
| 3 | **Your decks play** | Deck lines **303 of 305 non-basic: Dain 77/79, Frodo 76/76, Vrondiss 77/77, Slow Samurai (Konda) 73/73** (user, 2026-12-25; current numbers: `REVIEWER_STATUS.md` Coverage) · seeded 4-player games with the four decks run to the end in CI. The finish check allows **Mountain Stronghold** and **Cathedral of Serra** (Dain, banding) to play as basic lands, and no other replacement · "Known problems" in the game lists those two | Running beside milestone 2. Engine order: the six card batches of `notes/card-push-plan.md` (2026-12-11, from all four decks' triage). Draft slice plan for the rest: `notes/milestone-3-plan.md` (2026-12-17; starts on the user's go) |
| 4 | **Play against bots (target).** A human seat and a graphical interface (no text console; user, 2026-12-05). **The app must run on Windows** (user, 2026-11-29). **Form decided 2026-12-05, moved forward from this milestone's start (user):** a local browser page served by a .NET program in `mtg-play`, on `127.0.0.1` only (`PLAY-2026-12-05-human-seat-interface.md`) | You play a full 4-player game to the end against three bots piloting your decks | **Interface started early** (user, 2026-12-05): built in small slices alongside milestone 3, each playable with the cards that work then. UI-1 and UI-2 done (play 0.1.11 merged; the user installs zips by hand). **From 2026-12-17:** Play part B (Back button, Treasure wording, refusals shown) reaches the page with bot v1 step 2, after the combat preview; a new build for the user's PC only when the user asks (START §10.4). UI-3 and UI-4 after batches 4–6 unless the user moves them. The full game against bot v1 opponents waits for bot v1 and milestone 3 Engine O-9, the legend rule's choice of which to keep (704.5j, needs a decision type), moved here from milestone 3 (milestone 2 audit, 2026-12-17). |

## Milestone 1: done (2026-12-04)
All four commanders play as written in the engine and the compiler: Dáin (engine 0.3.25), Konda (0.3.26), Vrondiss (0.3.27–0.3.30), Frodo (0.3.26–0.3.31). The four decks are published by the compiler through `relay/` and play a seeded four-player game in the engine's CI (seeds 0–9, engine `f6a4b8c`), each unsupported card a basic land of its commander's colours. What it cost and what it doesn't show: `notes/milestone-1-review.md`.

## Milestone 3 release: the user's test round, then friends (user, 2026-12-23)
Goal: a soft release to friends at the end of milestone 3, after the user has tested it by hand.
1. **Test build, near 275 of the 305 deck lines (about 90%):** one Play slice re-pins to the current engine and decks and makes a Windows build the user can start easily. It comes with a list of the deck cards that don't work yet, and a simple way to report a bug that captures the seed and the game log.
2. **The user tests, at least one round.** Card work continues meanwhile. What the user finds is fixed before the release to friends.
3. **Release build, after the finish check:** a second Play slice re-pins to the finished engine and decks and makes the Windows build.

Both Windows builds are **self-contained**: unzip, double-click, no .NET install (user, 2026-12-23; replaces the 2026-12-10 note).

## Candidates after milestone 3 (not planned or built yet)
In the user's order (2026-12-25):
1. **Housework:** workflow and code tidy-up. Already asked for, before the long tail (item 2): split the big files and review the card schema for duplicates (user, 2026-12-23). That schema review also takes the schema version gaps and mutation coverage (`ENGINE-2026-12-23-e10-mana-dice-counts.md` point 5) and the whole-shape patterns engine D93 allows until then.
2. **More cards, alongside the rest:** Provisional items 5 (opponent pool) and 7 (common half and long tail, banding included), and the follow-ups that engine rulings leave for after milestone 3 (`ENGINE-2026-12-24-modes-cast-choices.md`, `ENGINE-2026-12-24-x-costs.md`).
3. **Deck Lab:** runs thousands of opening hands and solo games for a deck, and reports things like colors by turn 3 and how fast it wins unopposed.
4. **Deck building:** upgrades a deck or builds one from a commander, to a chosen strength from flavor to cEDH. It reuses Deck Lab.
5. **Bot personalities and a precon gauntlet** (the precons: Provisional item 5).
6. **Online play with friends** (waits until the game is more complete; limits: user, 2026-12-24).
   - **Goal:** the user and up to three friends play one Commander game together over the internet. The user hosts, friends join from a browser with nothing to install, and computer players fill empty seats.
   - **Hard limits:** nobody can see another player's hidden cards; strangers can't join; there is no public server to run or pay for.
   - **Until then** (every Play ruling keeps to this): don't build anything in `mtg-play` that makes a second human seat harder. No extra work for it now.
7. **Cube or draft.**
8. **A Commander game in the style of Shandalar.**

No fixed place yet: testing the user's own custom cards.

## Provisional (re-planned at the milestone-4 review)
5. **Opponent pool:** the 11 precons in the compiler's `data/decks-precon/` fully supported (current count: `REVIEWER_STATUS.md` Coverage). **Compiler long-tail slices are milestone 5 work** (Second Opinion, 2026-12-19): they run only while the compiler would otherwise be idle (waiting for its next engine batch), never ahead of a milestone 3 slice, ordered by precon cards first, then `notes/` mechanic buckets minus the cards passing in `card-status.tsv`.
6. **Deck dataset v1,** for one deck against precon pods: win rate with a confidence range; per card: win rate when drawn vs not, how often cast, how often stuck in hand; an A/B comparison of a one-card swap. Done when it runs from one command and a sanity swap (a land replaced by a blank card) shows the expected loss. The report names the bot version it used.
7. **The common half, then the long tail:** the ~60 blocks of `notes/universal-build-order.md` (upper bound 51% of cards), then everything else, old mechanics included: banding (702.22) is here, with Dain's Mountain Stronghold and Cathedral of Serra (user, 2026-12-25). Card-count target set at the end of 6.

## Structural pieces: each goes to the first firm milestone that needs it
Placed from the compiler's blocker list (which cards each gap blocks). Today's known placements:
| Piece | Ref | Goes to |
|---|---|---|
| Multiple card types (Artifact Land, Artifact Creature, Enchantment Creature): the engine loads single types only; about 1,600 Commander-legal cards; Ancient Den is in Dáin and Frodo, and 9 more cards compile and wait only on it (compiler `f2076dc`) | engine gap | 3 |
| Mana during casting (601.2g–h) | R-7 | 3 (commander casting didn't need it) |
| Protection (702.16) | queued keyword | 3 |
| Auras: Frodo's Ethereal Armor, All That Glitters (enchant creature) and Ossification (enchant basic land you control) | R-3, engine O-21 | 3 |
| Amounts not yet computed: X in a mana cost, die results (dice rolls shipped in 0.3.30; results tables are engine O-32), "this way", "that much", `triggerObject`, "its controller" (counts and "for each" shipped in 0.3.25) | engine O-27, O-32 | 3 |
| Token copies keep "enters with" replacements (707.5) | R-4 | 3, when a deck card needs it |
| Engine CI checks the compiler's output | R-5(b) | first piece done (`f6a4b8c`: every compiled card of the four decks loads and passes `check-card` in engine CI); the rest (the precons, the corpus) when milestone 5 needs it |
| Scenario files | R-8 | 4 (playing by hand makes them cheap) |
| Deck legality (903.5: 100 cards, singleton, colour identity) checked when a deck is loaded | Second Opinion 2026-12-04 | 5 (the first decks that aren't the user's; the four decks are legal as written) |

The rest of milestone 3 is the compiler's engine-gap queue: read it fresh from the compiler's `output/v06/blocker-triage.md` (its counts change every compiler push, so none are copied here). The structural pieces in the table above come first. Until the triage covers Slow Samurai (compiler O-23, ruled), it undercounts: 174 of the 226 distinct unsupported deck cards. **User, 2026-12-04:** Vrondiss is a combo deck; its combo pieces come first among its cards: Scourge of Valkas, Dragon Tempest, Wrathful Red Dragon, and indestructibility for Vrondiss (Mithril Coat, Heroic Intervention, Withstand Death). The engine must run a long optional trigger loop efficiently and end the game cleanly when players die.

## Ordering rule (START §4 points here)
Do the current milestone's finish line first. Within it: structural pieces before card-by-card work, then block frequency, with deck cards breaking ties. Milestone 2 may run beside 3 only if it has its own builder. Every ruling names the roadmap item it advances; one that advances none states why (a bug, or the user's override, recorded in one line).

## Reviews
- **Per card batch:** one review per pull request (START §3, user 2026-12-11); batches: `notes/card-push-plan.md`.
- **Milestone end (new, one page, user approves):** did the finish line pass by the machine numbers; what took longer than expected; reorder the next milestone. The Second Opinion checks it, as it does hard-to-undo designs.
- **Monthly proportion check:** as now (START §9).

## Risks this plan carries (reasoned, not measured)
- **The dataset is only as good as the bot.** A bot that misplays Equipment timing or combat undervalues exactly those cards. Every bot version is measured against the previous one and against the random agent.
- **Commander games are noisy.** Telling a one-card swap apart likely takes thousands of games per comparison, so runner speed is part of milestone 2's finish line.

## Where the bot, runner and interface live (user, 2026-11-29; started 2026-12-04)
**Repo `Natheddai/mtg-play` (C#), builder "Play"** (builder threads in this claude.ai project since 2026-12-05; pushes branches of `mtg-play`, reads only `mtg-reviewer`), so milestone 2 runs beside 3 and the engine stays rules-only. Play uses the engine only as a binary relayed through `relay/` and the compiler's decks through `relay/compiler-decks-<sha>/`. Slice 1 (`PLAY-2026-12-04-slice1.md`) runs on the public members `MtgEngine.dll` 0.3.31 already has. The engine's prerequisite (`ENGINE-2026-12-04-f6a4b8c.md`) adds a documented, versioned player surface (`PLAYER_API.md`): a per-seat view that hides other players' hands and libraries, a payable flag on each action, and the test back doors made internal, shipped as `dist/engine-player-<version>/`. Bot v1 (`notes/bot-v1-decisions.md`) is ruled after both: it scores its options with named weights from a profile file (`default` first; more styles later, matched to decks by win rate). The interface (milestone 4) lives in the same repo and must run on Windows: a local browser page (decided 2026-12-05), built in slices UI-1..UI-4 alongside milestone 3 (`PLAY-2026-12-05-human-seat-interface.md` lists them): UI-1 board, hand, life and clicking; UI-2 game log and clearer combat, bot v1 opponents; UI-3 one-click start in its own window; UI-4 card pictures if the user wants them.

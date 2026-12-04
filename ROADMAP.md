# Roadmap

**Approved by the user, 2026-11-29.** Replaced each milestone review, not appended.

Source: Second Opinion proposal `Natheddai/mtg-management` `proposals/2026-11-28-plan-structure.md`; milestones 1–4 firm, 5–7 provisional (user, 2026-11-28). The charter (what the project is for) is the goal paragraph of `REVIEWER_STATUS.md`.

**In plain terms:** this page lists the four steps to a game you can play against three bots, each with a finish line a machine can check. Every ruling names the step it moves forward. When a step's finish line passes, a one-page review asks what took longer than expected and what comes next, and you approve it. Steps 5–7 are only the direction; they are re-planned when step 4 is done. What's needed from you: the milestone reviews, and from milestone 4, playing the games.

## Firm milestones (in order)
| # | Milestone | Finish line (machine-checkable) | Status |
|---:|---|---|---|
| 1 | **Commander basics** (CR 903) and **the four commanders** | Dáin, Frodo, Vrondiss and Konda are each fully supported · a 4-player game runs from the four decklists, with every still-unsupported card replaced by a basic land of its commander's colours · the 903 tests pass in CI | **Finish line passed** (engine `f6a4b8c`, compiler `cb453d1`, 2026-12-04; review `notes/milestone-1-review.md`, awaiting the user's approval). Command zone done (0.3.23 `04ed6c9`, 0.3.24 `5f7cf77`); computed amounts done (0.3.25 `8c02061`); the list below is done. Re-decided by the user 2026-11-29 (replaces the R-9 reading of the same day) |
| 2 | **Bot v1 + headless game runner.** The bot answers the engine's existing decision requests with legal, sensible choices; the runner plays N seeded 4-player games and writes one record per game from the log | 1,000 seeded 4-player games finish with no stall or crash, and every replay matches · bot v1 wins ≥ 70% of 1,000 games against three random-1 players, seats rotated, capped games counted as non-wins (user, 2026-12-04) · ≤ 5% of bot v1's games hit the 60-turn cap · the user watches a few game summaries and says they look like Magic · games/sec is reported in CI (closes R-1) | **Started 2026-12-04** (user): repo `Natheddai/mtg-play`, builder "Play"; slice 1 ruled (`PLAY-2026-12-04-slice1.md`: runner, random-1, records, replay check, CI on Windows and Linux, games/sec). Engine prerequisite ruled (`ENGINE-2026-12-04-f6a4b8c.md`: the documented, versioned player surface with a per-seat view). Bot v1's play rules and scoring decided by the user (`notes/bot-v1-decisions.md`); its ruling follows Play slice 1 and engine 0.3.32 |
| 3 | **Your decks play** | Deck lines **Dain 79/79, Frodo 76/76, Vrondiss 77/77, Slow Samurai (Konda) 73/73 non-basic** (27 Plains; corrected 2026-12-04 from 70, the deck file has 73 distinct non-basic names) (current numbers: `REVIEWER_STATUS.md` Coverage) · seeded 4-player games with the four decks run to the end with nothing unsupported, in CI | See Status Coverage |
| 4 | **Play against bots (target).** A human seat and an interface. **The app must run on Windows** (user, 2026-11-29); desktop app or browser is decided at the start of this milestone | You play a full 4-player game to the end against three bots piloting your decks | Not started |

## What's left of milestone 1 (the one ordered list; Status points here)
Each commander → what it still needs. Engine slices in this order, and the compiler follows each one:
1. **Dáin** (vigilance, haste; "Whenever Dáin attacks, he deals damage equal to the number of Dwarves you control to each opponent"): engine done (0.3.25). Compiler: **done** (`cf0b6e3`, 0.3.25): Dáin is fully supported.
2. **Konda** (vigilance, indestructible, bushido 5): engine **done** (0.3.26, `be8fbc9`); compiler **done** (`1f6416d`): **Konda is fully supported**. Was engine slice 2: "blocks / becomes blocked" triggers + the bushido keyword (702.45). Bushido is on 18 of the deck's 70 non-basic cards (Second Opinion's count at compiler `4e19593`). 
3. **Vrondiss** ("Enrage — whenever Vrondiss is dealt damage, you may create a 5/4 red and green Dragon Spirit token with 'When this token deals damage, sacrifice it'"; "whenever you roll one or more dice, you may have Vrondiss deal 1 damage to itself"):
   - engine slice 2: the "is dealt damage" trigger;
   - slice 3: "you may", `createToken` in a trigger with colours (R-2), and a token that has its own triggered ability ("deals damage"): **engine done** (0.3.27, 0.3.29);
   - slice 5: dice, and "roll one or more dice" as a trigger: **engine done** (0.3.30, `aeb63a9`; the full chain is tested). Compiler: **done** (`5cbb358`): **Vrondiss is fully supported**.
4. **Frodo** ("Whenever Frodo enters or attacks, you may attach target Equipment you control with mana value 2 or 3 to Frodo"; "During your turn, prevent all damage that would be dealt to Frodo"):
   - slices 2–3: one ability with two trigger events, and attach as a trigger effect with a target selected by mana value: **engine done** (0.3.26, 0.3.28; "you may" 0.3.29);
   - slice 4: a prevention effect that applies only during your turn (615): **engine done** (0.3.31, `b5ef9a4`; 615.10 for every static prevention). Compiler: **done** (`cb453d1`, 0.3.31): **Frodo is fully supported; all four commanders play as written**.
5. **The four-deck game**, slice 6:
   - the compiler publishes the four decks' compiled cards, plus the list of cards still unsupported, through `relay/`: **done** (`6d18ab9`, 0.3.30 pin, relayed); republished after the 0.3.31 re-pin: **done** (`cb453d1`, relayed as `relay/compiler-decks-cb453d1/`);
   - the engine runs a seeded 4-player game from them in CI: **done** (`f6a4b8c`, seeds 0-9, R-5(b) load and `check-card` of every compiled card), with every unsupported card a basic land of its commander's colours (for a two-colour commander, the two basics alternate in decklist order);
   - this is also the first piece of R-5(b).

## Provisional (re-planned at the milestone-4 review)
5. **Opponent pool:** the 11 precons in the compiler's `data/decks-precon/` fully supported (current count: `REVIEWER_STATUS.md` Coverage).
6. **Deck dataset v1,** for one deck against precon pods: win rate with a confidence range; per card: win rate when drawn vs not, how often cast, how often stuck in hand; an A/B comparison of a one-card swap. Done when it runs from one command and a sanity swap (a land replaced by a blank card) shows the expected loss. The report names the bot version it used.
7. **The common half, then the long tail:** the ~60 blocks of `notes/universal-build-order.md` (upper bound 51% of cards), then everything else, old mechanics included. Card-count target set at the end of 6.

## Structural pieces: each goes to the first firm milestone that needs it
Placed from the compiler's blocker list (which cards each gap blocks). Today's known placements:
| Piece | Ref | Goes to |
|---|---|---|
| Multiple card types (Artifact Land, Artifact Creature, Enchantment Creature): the engine loads single types only (`COMPILER_README.md` 0.3.22, lines 261 and 302); about 1,600 Commander-legal cards; Ancient Den is in Dáin and Frodo, and 9 more cards compile and wait only on it (compiler `f2076dc`) | engine gap | 3 |
| Mana during casting (601.2g–h) | R-7 | 3 (commander casting didn't need it) |
| Protection (702.16) | queued keyword | 3 |
| Auras (Open the Armory's Aura half is a Dain card) | R-3, engine O-21 | 3 |
| Amounts not yet computed: X in a mana cost, die results, "this way", "that much", `triggerObject`, "its controller" (counts and "for each" shipped in 0.3.25) | engine O-27 | 3 (die results: 1, slice 5) |
| Token copies keep "enters with" replacements (707.5) | R-4 | 3, when a deck card needs it |
| Engine CI checks the compiler's output | R-5(b) | 2 (the runner leans on it) |
| Scenario files | R-8 | 4 (playing by hand makes them cheap) |

The rest of milestone 3 is the compiler's engine-gap queue: read it fresh from the compiler's `output/v06/blocker-triage.md` (its counts change every compiler push, so none are copied here). The structural pieces in the table above come first.

## Ordering rule (START §4 points here)
Do the current milestone's finish line first. Within it: structural pieces before card-by-card work, then block frequency, with deck cards breaking ties. Milestone 2 may run beside 3 only if it has its own builder. Every ruling names the roadmap item it advances; one that advances none states why (a bug, or the user's override, recorded in one line).

## Reviews
- **Per push:** as now (START §3).
- **Milestone end (new, one page, user approves):** did the finish line pass by the machine numbers; what took longer than expected; reorder the next milestone. The Second Opinion checks it, as it does hard-to-undo designs.
- **Monthly proportion check:** as now (START §9).

## Risks this plan carries (reasoned, not measured)
- **The dataset is only as good as the bot.** A bot that misplays Equipment timing or combat undervalues exactly those cards. Every bot version is measured against the previous one and against the random agent.
- **Commander games are noisy.** Telling a one-card swap apart likely takes thousands of games per comparison, so runner speed is part of milestone 2's finish line.

## Where the bot, runner and interface live (user, 2026-11-29)
**A new builder chat and repo** (working name `mtg-play`, C#), not engine slices, so milestone 2 can run beside 3 and the engine stays rules-only. It drives the engine's published build, relayed through `relay/` like the checker; every decision it must answer is already a public request type (`PriorityActionRequest`, `TargetSelectionRequest`, `ManaPaymentRequest`, …). **Starts when the user chooses** (user, 2026-11-29): a separate chat and repo, independent of how far milestone 1 has got. Before it starts: the user creates the repo; the engine adds one item: document and version what a player program may call. `MtgEngine.dll`, with the public `GameEngine.SubmitDecision` and every request/response record, already ships in `relay/engine-checkcard-<version>/`, so the work is the documented, versioned surface, not a new build; the reviewer writes the new builder's first ruling and Start doc. The interface (milestone 4) lives in the same repo and must run on Windows; its form is decided then.

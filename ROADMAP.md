# Roadmap

**Approved by the user, 2026-11-29.** Replaced each milestone review, not appended.

Source: Second Opinion proposal `Natheddai/mtg-management` `proposals/2026-11-28-plan-structure.md`; milestones 1–4 firm, 5–7 provisional (user, 2026-11-28). The charter (what the project is for) is the goal paragraph of `REVIEWER_STATUS.md`.

**In plain terms:** this page lists the four steps to a game you can play against three bots, each with a finish line a machine can check. Every ruling names the step it moves forward. When a step's finish line passes, a one-page review asks what took longer than expected and what comes next, and you approve it. Steps 5–7 are only the direction; they are re-planned when step 4 is done. What's needed from you: the milestone reviews, and from milestone 4, playing the games.

## Firm milestones (in order)
| # | Milestone | Finish line (machine-checkable) | Status |
|---:|---|---|---|
| 1 | **Commander basics** (CR 903): command zone, casting a commander with tax, return to the command zone, 21 commander damage, 40 life | A 4-player game starts from the three real decklists (one used twice) (commanders in the command zone, 40 life) and runs; the 903 tests pass in CI | Command zone done (0.3.23 `04ed6c9`, 0.3.24 `5f7cf77`). Deck features: computed amounts done (0.3.25 `8c02061`); trigger events ruled (`ENGINE-2026-11-29-684f7ce.md`). Real decklists stay the finish line (user, 2026-11-29): deck features needed for that game come into milestone 1 |
| 2 | **Bot v1 + headless game runner.** The bot answers the engine's existing decision requests with legal, sensible choices; the runner plays N seeded 4-player games and writes one record per game from the log | 1,000 seeded 4-player games finish with no stall or crash, and every replay matches · bot v1 beats the random agent (the fuzz agent) by a margin set as a number in milestone 2's first ruling · games/sec is reported in CI (closes R-1) | Not started. May run beside 3 if it has its own builder |
| 3 | **Your decks play** | Deck lines **Dain 79/79, Frodo 76/76, Vrondiss 77/77** (current numbers: `REVIEWER_STATUS.md` Coverage) · seeded 4-player games with those decks run to the end with nothing unsupported, in CI | See Status Coverage |
| 4 | **Play against bots (target).** A human seat and an interface; the form (desktop app or browser) is decided at the start of this milestone | You play a full 4-player game to the end against three bots piloting your decks (one deck twice, or a fourth deck) | Not started |

## Provisional (re-planned at the milestone-4 review)
5. **Opponent pool:** the 11 precons in the compiler's `data/decks-precon/` fully supported (50/652 distinct cards today).
6. **Deck dataset v1,** for one deck against precon pods: win rate with a confidence range; per card: win rate when drawn vs not, how often cast, how often stuck in hand; an A/B comparison of a one-card swap. Done when it runs from one command and a sanity swap (a land replaced by a blank card) shows the expected loss. The report names the bot version it used.
7. **The common half, then the long tail:** the ~60 blocks of `notes/universal-build-order.md` (upper bound 51% of cards), then everything else, old mechanics included. Card-count target set at the end of 6.

## Structural pieces: each goes to the first firm milestone that needs it
Placed from the compiler's blocker list (which cards each gap blocks). Today's known placements:
| Piece | Ref | Goes to |
|---|---|---|
| Multiple card types (Artifact Land, Artifact Creature, Enchantment Creature): the engine loads single types only (`COMPILER_README.md` 0.3.22, lines 261 and 302); about 1,600 Commander-legal cards; Ancient Den is in Dáin and Frodo, and 9 more cards compile and wait only on it (compiler `f2076dc`) | engine gap | 3 |
| Mana during casting (601.2g–h) | R-7 | 3 (or 1, if commander casting needs it) |
| Protection (702.16) | queued keyword | 3 |
| Auras (Open the Armory's Aura half is a Dain card) | R-3, engine O-21 | 3 |
| X and "for each" amounts (defined, not implemented) | engine `docs/BLOCK_MAP.md` | 3 |
| Token copies keep "enters with" replacements (707.5) | R-4 | 3, when a deck card needs it |
| Engine CI checks the compiler's output | R-5(b) | 2 (the runner leans on it) |
| Scenario files | R-8 | 4 (playing by hand makes them cheap) |

The rest of milestone 3 is the compiler's engine-gap queue, by cards whose only gap it is (triage `9665132`): other entry effects incl. O-15 (6); new keywords: shroud, can't be blocked, protection, landwalk (4); conditional statics (4); multi-face beyond Adventure (4); new trigger events (3, blocks 26); `createToken` in triggers (3, blocks 16: Gold Pan, Goldvein Pick, Thorin); rules changes (3); mass spell pumps and grants (3). Also: hybrid mana costs (O-14, Iron Lad). Engine `describe` doesn't render cost-modifier abilities (shows the name line only).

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
**A new builder chat and repo** (working name `mtg-play`, C#), not engine slices, so milestone 2 can run beside 3 and the engine stays rules-only. It drives the engine's published build, relayed through `relay/` like the checker; every decision it must answer is already a public request type (`PriorityActionRequest`, `TargetSelectionRequest`, `ManaPaymentRequest`, …). **Starts once milestone 1 lands** (the bot needs commanders to play Commander). Before then: the user creates the repo; the engine adds one item: document and version what a player program may call. `MtgEngine.dll`, with the public `GameEngine.SubmitDecision` and every request/response record, already ships in `relay/engine-checkcard-<version>/`, so the work is the documented, versioned surface, not a new build; the reviewer writes the new builder's first ruling and Start doc. The interface (milestone 4) lives in the same repo; its form is decided then.

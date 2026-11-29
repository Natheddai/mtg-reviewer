# Roadmap

**DRAFT, 2026-11-29: waiting for the user's approval.** Until approved, `REVIEWER_STATUS.md` "Engine queue" stays in force. On approval: delete that section, add the ordering rule below to START §4, and remove this line.

Source: Second Opinion proposal `Natheddai/mtg-management` `proposals/2026-11-28-plan-structure.md`; milestones 1–4 firm, 5–7 provisional (user, 2026-11-28). The charter (what the project is for) is the goal paragraph of `REVIEWER_STATUS.md`.

**In plain terms:** this page lists the four steps to a game you can play against three bots, each with a finish line a machine can check. Every ruling names the step it moves forward. When a step's finish line passes, a one-page review asks what took longer than expected and what comes next, and you approve it. Steps 5–7 are only the direction; they are re-planned when step 4 is done. What's needed from you: approve this page, and choose where the bot, the game runner and the interface are built (end of page).

## Firm milestones (in order)
| # | Milestone | Finish line (machine-checkable) | Status |
|---:|---|---|---|
| 1 | **Commander basics** (CR 903): command zone, casting a commander with tax, return to the command zone, 21 commander damage, 40 life | A 4-player game starts from the three real decklists (commanders in the command zone, 40 life) and runs; the 903 tests pass in CI | In design: `ENGINE-2026-11-29-9919ea8.md` (walkthrough) |
| 2 | **Bot v1 + headless game runner.** The bot answers the engine's existing decision requests with legal, sensible choices; the runner plays N seeded 4-player games and writes one record per game from the log | 1,000 seeded 4-player games finish with no stall or crash, and every replay matches · bot v1 beats the random agent (the fuzz agent) by a measured margin · games/sec is reported in CI (closes R-1) | Not started. May run beside 3 if it has its own builder |
| 3 | **Your decks play** | Deck lines **Dain 79/79, Frodo 76/76, Vrondiss 77/77** (13/12/13 at compiler `fb9e670`) · seeded 4-player games with those decks run to the end with nothing unsupported, in CI | 38 of 232 cards supported |
| 4 | **Play against bots (target).** A human seat and an interface; the form (desktop app or browser) is decided at the start of this milestone | You play a full 4-player game to the end against three bots piloting your other decks | Not started |

## Provisional (re-planned at the milestone-4 review)
5. **Opponent pool:** the 11 precons in the compiler's `data/decks-precon/` fully supported (50/652 distinct cards today).
6. **Deck dataset v1,** for one deck against precon pods: win rate with a confidence range; per card: win rate when drawn vs not, how often cast, how often stuck in hand; an A/B comparison of a one-card swap. Done when it runs from one command and a sanity swap (a land replaced by a blank card) shows the expected loss. The report names the bot version it used.
7. **The common half, then the long tail:** the ~60 blocks of `notes/universal-build-order.md` (upper bound 51% of cards), then everything else, old mechanics included. Card-count target set at the end of 6.

## Structural pieces: each goes to the first firm milestone that needs it
Placed from the compiler's blocker list (which cards each gap blocks). Today's known placements:
| Piece | Ref | Goes to |
|---|---|---|
| Mana during casting (601.2g–h) | R-7 | 3 (or 1, if commander casting needs it) |
| Protection (702.16) | queued keyword | 3 |
| Auras (Open the Armory's Aura half is a Dain card) | R-3, engine O-21 | 3 |
| X and "for each" amounts (defined, not implemented) | engine `docs/BLOCK_MAP.md` | 3 |
| Token copies keep "enters with" replacements (707.5) | R-4 | 3, when a deck card needs it |
| Engine CI checks the compiler's output | R-5(b) | 2 (the runner leans on it) |
| Scenario files | R-8 | 4 (playing by hand makes them cheap) |

The rest of milestone 3 is the compiler's engine-gap queue, by cards whose only gap it is (triage `9665132`): other entry effects incl. O-15 (6); new keywords: shroud, can't be blocked, protection, landwalk (4); conditional statics (4); multi-face beyond Adventure (4); new trigger events (3, blocks 26); `createToken` in triggers (3, blocks 16); rules changes (3); mass spell pumps and grants (3).

## Ordering rule (goes into START §4 on approval)
Do the current milestone's finish line first. Within it: structural pieces before card-by-card work, then block frequency, with deck cards breaking ties. Milestone 2 may run beside 3 only if it has its own builder. Every ruling names the roadmap item it advances; one that advances none states why (a bug, or the user's override, recorded in one line).

## Reviews
- **Per push:** as now (START §3).
- **Milestone end (new, one page, user approves):** did the finish line pass by the machine numbers; what took longer than expected; reorder the next milestone. The Second Opinion checks it, as it does hard-to-undo designs.
- **Monthly proportion check:** as now (START §9).

## Risks this plan carries (reasoned, not measured)
- **The dataset is only as good as the bot.** A bot that misplays Equipment timing or combat undervalues exactly those cards. Every bot version is measured against the previous one and against the random agent.
- **Commander games are noisy.** Telling a one-card swap apart likely takes thousands of games per comparison, so runner speed is part of milestone 2's finish line.

## Open decision (user): where the bot, runner and interface live, and who builds them
| Option | For | Against |
|---|---|---|
| **A. Engine slices** (same repo, same builder) | No new chat, no new relay | Milestone 2 waits behind every engine slice, so 2 can't run beside 3; bot heuristics sit next to rules code that forbids per-card logic (I9) |
| **B. New builder + repo** (e.g. `mtg-play`, C#) that drives the engine's published build, relayed like the checker is now | 2 runs beside 3; the engine stays rules-only; the bot can be rewritten freely | A third builder chat and one more relay per engine release |

**Reviewer's recommendation: B, starting once milestone 1 lands** (the bot needs commanders to play Commander). It fits what already works: the engine publishes a framework-dependent build for the checker, and every decision the bot must answer is already a public request type (`PriorityActionRequest`, `TargetSelectionRequest`, `ManaPaymentRequest`, …). The engine would add one item: publish the game API (not only `check-card`) with each release. The interface (milestone 4) would live in the same repo; its form is decided then.

# Play ruling — interface slice 2 (UI-2): following the game

Date: 2026-12-12 · **Builder model: Opus** (the page's server boundary and what the human seat may see, P2 through HTTP). Fresh thread. Roadmap: **milestone 4** (play against bots), interface slices alongside milestone 3 (`PLAY-2026-12-05-human-seat-interface.md`, "Later slices" item 2).

**In plain terms:** the next screen step. You get a running log beside the board that tells you what happened between your decisions (who cast what, what died, life changes, attacks and blocks), a clear combat panel during combat showing who attacks whom and who blocks what, graveyards and exile you can open and read card by card, and how much commander damage you have dealt to each opponent (your ask, 2026-12-12), beside the damage their commanders have dealt to you. Searching your library and using a card's ability from your hand get plain words (your report on Sunblade Samurai's Channel, 2026-12-12): the page says how many cards you may take, warns before you take none, and says the card is used from your hand. It also closes the one security gap found in step 1: another website open in your browser will no longer be able to send clicks to your game. It costs one Opus session and needs nothing new from the engine. What it doesn't do yet: it can't tell you in advance what a fight will do (that waits for the engine's combat preview), it can't replay a saved game (step UI-3), and your opponents are still the random players (bot v1 isn't built). **Needed from you:** after it's built, play a game and say what feels wrong.

## Why this ruling now (the UI-1 review's condition)
The UI-1 review (`PLAY-2026-12-05-ui-slice1-review.md`, "Next for Play") said UI-2 "is ruled after the user's Windows try, unless the engine's combat preview is relayed first". The try happened: the user's first human playtest on Windows (2026-12-10, play 0.1.4) led to the auto-pass, target hint, mana-tapping and build-version slices (`PLAY-2026-12-10-autopass-review.md`, `-repin-0.3.34.md`, `-build-version-review.md`; Play O-14, O-15). The combat preview has not been built (engine `PlayerApi` is 1.1.1, no preview). So UI-2 is ruled now and goes before bot v1 step 2.

## 0. Before starting
1. **Order:** the re-pin `PLAY-2026-12-12-repin-0.3.37.md` (play 0.1.9) merges first; branch this slice from `origin/main` after it. Two Play builders never work at once. If the engine's combat preview is relayed before this slice starts, bot v1 step 2 goes first (the interface plan's queue rule); once started, this slice finishes first.
2. Commits, in order: `PLAY-2026-12-05-ui-slice1-review.md` verbatim to `rulings/` (still missing there; it carries finding 1), the re-pin's review verbatim if the reviewer wrote one, this ruling verbatim; then the code; then `HANDOFF.md` and the report.
3. Play version **0.1.10** (the human agent's version is the play version; bots unchanged, so their versions stay).
4. No walkthrough: the design is written here, no new engine surface is used and the saved record does not change. If the build needs either, stop and ask.

## 1. Close the cross-site gap (UI-1 review finding 1)
- Reject any request whose `Host` is not `127.0.0.1:<port>` or `localhost:<port>`.
- Reject any `POST` whose `Origin`, when present, is not one of those two, or whose `Content-Type` is not `application/json`.
- A rejected request changes nothing in the game and gets a short plain-text error (403 or 415). The page's own calls send `Content-Type: application/json` and keep working.
- One test per check, each with its ablation shown failing (a foreign `Host` on `GET /api/state`; a foreign `Origin` on `POST /api/answer`; a `text/plain` body on `POST /api/answer`).

## 2. The game log
- **Built only from the human seat's own views (P2).** The server takes the human seat's `View()` after every engine step of the session (any seat's decision) and writes a line for what changed between two consecutive views: turn and step changes, a spell or ability put on the stack and leaving it, a permanent entering or leaving the battlefield (and to which public zone), a card added to a graveyard or exile, life, poison and commander damage changes, attackers declared and at whom, blockers and what they block, a player losing or leaving. Where a view doesn't say who caused a change, the line says what happened, not who did it. Never a hidden card: nothing that isn't in the view is named (another seat's draw is "Seat 2 drew a card" from its hand size, never what).
- **It is an approximation, said once on the page** ("built from what you can see; some steps may be grouped"). The engine's seat-filtered event history (Play O-12a, `PLAYER_API.md` §3) stays an engine ask, and the report says what the log can't show without it.
- **Deterministic:** no clock; the same game gives the same log lines. The log is shown, not saved (saving games is UI-3; `out/human-games.jsonl` is unchanged).
- On the page: a panel beside the board, newest at the bottom, scrolled to the end as lines arrive, using the page's own card names (click a name to read the card, as on the board).

## 3. Combat, easier to follow
- Input stays as UI-1 built it (click attacker, then the player; click blocker, then the attacker), from the request's own options.
- New: during combat steps, a combat panel lists each attacking creature with the player it attacks and the creatures blocking it, from `PermanentView.AttackingPlayer` and `BlockingAttackers` only; the attacked player's area and the attacking creatures are marked on the board. This holds for every seat's attacks, not only yours.
- **Not in this slice:** any forecast of damage, deaths or life after the fight. The page computes no combat result (P2, "no rules logic in Play"). A forecast waits for the engine's combat preview (engine `PlayerApi` combat preview, reviewer queue) and gets its own slice.

## 4. Graveyards, exile and commander damage
**Commander damage you have dealt (added 2026-12-12 at the user's ask, before any builder committed this ruling).** Each opponent's panel shows how much combat damage your commander has dealt that player (903.10a), next to the damage that player's commander has dealt you, which UI-1 already shows. Read it from that opponent's `SeatView.CommanderDamageTaken`, the entries whose commander is yours (the page already receives every seat's list with `fromSeat`); per commander if a seat ever has two. Public information (903.10a), so P2 holds; the page adds amounts and computes nothing else (no "21 means lost": the engine decides that, 704.6c). A test pins it with a scripted game in which your commander deals combat damage to an opponent, and the screenshot of §7 shows it.

UI-1 already lists each graveyard (a button per seat), the exile panel and commander damage taken. UI-2: every card listed in a graveyard or exile opens its card text (`CardFacts`) like a card on the board, and each list shows who owns it. If any of this is already there, say so and leave it.

## 4b. Searches and abilities used from the hand (added 2026-12-12 at the user's ask, before any builder committed this ruling)
The user's report: Sunblade Samurai's Channel ("{2}, Discard this card: Search your library for a basic Plains card, reveal it, put it into your hand, then shuffle. You gain 2 life.") played correctly, but the page hid it. Checked at play `c3f5ff0` and engine `72e517c`: the menu says only "Activate Sunblade Samurai" (`actionLabel`), the search heading shows the engine's purpose string ("all to hand"), every card is "Card #N" (library cards are hidden from the view, so the page has no names: an engine fix, ruled in `ENGINE-2026-12-12-72e517c-card-text.md`), and "Take these" with nothing picked finds nothing without a word. Finding nothing was legal: a search for a stated kind of card may come up empty (701.23b), so the engine's `Min` is 0. What the page does in this slice, from the request alone (no rules logic, P2):
- **Search heading in plain words:** "Search your library: take up to N card(s)" from `Max`, or "take N" / "take M to N" from `Min`..`Max`; when `Min` is 0, add "You may take none." Keep the engine's purpose text on a second line as the engine's own words.
- **Taking none asks first:** with `Min` 0 and nothing picked, the button reads "Take none" and asks once ("Take no card from this search?" Yes / Back) before answering. Picking a card changes it back to "Take these (n)".
- **The cards:** label them "Matching card 1..n" in the request's order instead of "Card #id", and the hint says the next engine update names them. When the engine's names arrive (a later re-pin), the page uses them; that is not this slice.
- **Abilities used from the hand:** when the `ActivateAbility` action's object is in the seat's own hand, the menu reads "Use <name> from your hand" (with "(ability n)" kept when the index is above 0). The ability's own sentence waits for the engine fix above.
- **Tests:** the page's prompt tests (or, where the page code has none, a scripted step with a screenshot in the report) pin the heading for `Min` 0 and `Min` = `Max`, the "Take none" confirmation, and the hand label.

## 5. Not in this slice (and where each goes)
- **Saving a game and stepping through it again (Play O-14):** UI-3, as the interface plan says. It changes what is saved, a record design item that UI-3 rules with its own walkthrough.
- **Bot v1 as opponent:** when bot v1 is built (milestone 2); opponents stay random-2.
- **A "Back" step before a cast (O-15), "start over" (O-13), letters on the mana circles (UI-1 finding 3):** not asked by the user; each waits for the user's ask.

## 6. Tests
- The non-interference test is extended to the log: swapping hidden library cards leaves every log line byte-for-byte the same, and no hidden id appears in it (with its ablation).
- One test per log line kind listed in §2 that the pinned decks reach in a scripted game, with the expected line; a kind the decks can't reach is listed as not tested.
- The page's scripted games (seeds 0–2) still play to the end with `replayOk`, 0 rejections; `human-scripted.jsonl` stays byte-identical across Windows and Linux (`cross-os`).
- Every new scenario test validates replay from the log (P4).

## 7. Report and the Windows screen
Starts with `git log -3 --oneline` and `git status --short`. PR link, head SHA, CI line (both systems, every job). Ablations shown failing (one line each). Four screenshots (headless Chromium) under `reports/ui-2/`: the log after a few turns, the combat panel with an attack and a block, an open graveyard with a card's text; the commander damage you dealt is visible in one of them. A fourth: a search with "You may take none" and the "Take none" question (§4b). What the log can't show without the engine's event history. Then the Windows screen exactly as `PLAY-2026-12-12-repin-0.3.37.md` §4, showing "version 0.1.10 (engine 0.3.37)". Mistakes and failures; engine findings for the reviewer to carry. Then stop for review.

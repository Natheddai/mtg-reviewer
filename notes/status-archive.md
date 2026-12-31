# Reviewer status archive (append only; never edited or deleted)

Text moved out of `REVIEWER_STATUS.md` to keep it within its budgets (START §10.3). Newest block last. Read only when a pointer in the status names a block.

## 2026-12-17 trim: the whole status as it stood at `0fcf1ad`

#### Reviewer status (State; replaced, not appended)

**What it's for (user, 2026-11-28):** "At the very least I want to be able to play a game of commander vs ai bots, as well as have a bot play my deck(s) against other ai bots in order to develop a dataset on that deck to inform upgrades, downgrades, sidegrades, and have fun of course. With potential other features being thought of along the way." Milestones: `ROADMAP.md` (approved 2026-11-29); every ruling names the item it advances.

**Goal (user, 2026-11-27): a universal Commander rules engine that can play any card, because nothing is hard-coded.** The four decks are the yardstick and the priority order, never the scope: every mechanic is built as the general rule, and the decks only decide what comes first. Deprecated mechanics (banding, phasing, morph, flip cards…) are in scope too, since Commander allows old cards; ante is banned in Commander. **Work order (2026-11-27):** `notes/universal-build-order.md`, built from the frequency of Forge's building blocks across all 32,643 Commander-legal cards (the note's own counts use 31,597, from a paper filter the compiler later found drops 1,046 legal cards): about 60 blocks cover roughly half of all cards (an upper bound). Engine slices follow it, with the decks as yardstick and tie-breaker. The engine's map of each block to its vocabulary (supported / partial / missing, from the names only) is its `docs/BLOCK_MAP.md` (J7, `ff5def8`). Forge files (GPL-3.0) never enter our repos. Each review asks: is this the general mechanic, or a special case shaped by one card? Special cases so far, to generalise when next touched: `eachCreatureOpponentsControl` (→ "each [selector]"), `targetArtifactOrCreatureYouControl` (→ a general target selector), `firstMainPhase` (→ any phase/step trigger).

Updated 2026-12-12 (Treasure, refusal and cancel built and merged, engine PR 15 `4544929`, 0.3.40, PlayerApi 1.4.0: `ENGINE-2026-12-12-a1ce72f-review.md`, `relay/engine-player-0.3.40/` added and `engine-player-0.3.37` removed, so Play part B can start; Play re-pin part A built and merged, Play PR 12 `18001a7`, play 0.1.11 on engine 0.3.39: `PLAY-2026-12-12-cc4c06b-review.md`, auto-pass skipping mana abilities accepted at the user's ask, O-21 carried as an engine ask; Play re-pin ruled at the user's ask: `PLAY-2026-12-12-repin-0.3.39.md`, 0.3.39 now and 0.3.40 as part B; Treasure walkthrough approved with changes, engine PR 15 `0848ff3`: `ENGINE-2026-12-12-0848ff3.md`, builder builds on the same PR; card text built and merged, engine PR 14 `412767f`, 0.3.39: `ENGINE-2026-12-12-2381390-review.md`; card-text walkthrough `191d33b` approved with changes before it; card batch 3's engine half merged, engine PR 13 `d4d8d32`, 0.3.38, with the double strike fix; card batch 2 done, both halves; Play re-pin and UI-2 ruled, decks `87975a7` relayed). Last merges: engine PR 15 `4544929` (0.3.40, DSL v0.27, PlayerApi 1.4.0; `ENGINE-2026-12-12-a1ce72f-review.md`), engine PR 14 `412767f` (0.3.39, DSL v0.27, PlayerApi 1.3.0; `ENGINE-2026-12-12-2381390-review.md`), engine PR 13 `d4d8d32` (0.3.38, DSL v0.27, PlayerApi 1.2.0; `ENGINE-2026-12-12-8b49347-review.md`), engine PR 12 `72e517c` (0.3.37, DSL v0.26, PlayerApi 1.1.1), compiler PR 10 `87975a7` (re-pin 0.3.37 + batch 2 patterns), compiler PR 11 `a01f63c` (compiler-only side job), Play PR 12 `18001a7` (0.1.11, engine 0.3.39; `PLAY-2026-12-12-cc4c06b-review.md`), Play PR 9 `c3f5ff0` (0.1.8); reviewer PR 42 `c4a1407` (compiler batch 2 review), PR 43 `2be122f` (batch 3 engine ruling), PR 45 `21640bf` (compiler-only side job), PR 46 (Play re-pin + UI-2 rulings, decks `87975a7` relayed), PR 47 (batch 3 walkthrough review, UI-2 amendment), PR 48 (card-text engine ruling, UI-2 §4b search wording), PR 49 (R-9 parked: plain-word prompts), PR 50 (double strike addendum to batch 3), PR 51 (compiler PR 11 review, merged `a01f63c`; K5 added to the addendum), PR 52 (UI-2 §1b workflow hardening), PR 53 (engine and compiler security rulings: card-text release check and pins, compiler CI ruling, R-11), PR 54 (Play PR 10 review, merged `358cb6f`; relay housekeeping), PR 55 (compiler PR 12 review, CI and test-tool pinning, merged `25ce404`), PR 56 (Play PR 11 review, UI-2, merged `ffebf17`), PR 57 (Treasure, refusal and cancel ruling), PR 58 (engine PR 13 review, batch 3, merged `d4d8d32`; relayed 0.3.38), PR 59 (card-text walkthrough review, engine PR 14 `191d33b`), PR 60 (engine PR 14 build review, merged `412767f`; relayed `engine-player-0.3.39`), PR 61 (Treasure walkthrough review, engine PR 15 `0848ff3`, approved with changes), PR 62 (Play re-pin ruling 0.3.39 + part B 0.3.40), PR 63 (Play PR 12 build review, merged `18001a7`, play 0.1.11), PR 64 (engine PR 15 build review, merged `4544929`, 0.3.40; relayed `engine-player-0.3.40`). Older history: rulings, reports and git log. **History rewritten 2026-12-10:** files written before then cite old commit IDs (maps in the 2026-12-10 review files).

**Standing process (user):** builders work on branches and open pull requests; `main` has a GitHub ruleset (PR required, no force-push); the review thread merges a pull request itself (merge commit) once its verdict approves and CI is green on the head, without asking the user (2026-12-05, repeated 2026-12-10). The user decides direction and Magic rules only. **One review per card batch** (user, 2026-12-11; START §3). **No builds to the user's PC** until the user asks (2026-12-10); Play deck refreshes wait with it. The user asked for the Play re-pin to the newest engine and decks on 2026-12-12 (merged as Play PR 10; the PC still shows 0.1.8 until it is copied there), which is that ask. The user's PC shows "version 0.1.8 (engine 0.3.35)" on the page's start screen (user's screenshot, 2026-12-12), so the 0.1.8 copy reached it. Engine and Play are on .NET 10 LTS; the user has it installed. Milestone 1 done; milestone 2 (bot v1, Play) runs beside milestone 3 (decks); the interface is a local browser page (`PLAY-2026-12-05-human-seat-interface.md`).

##### Heads and open rulings
| Repo | Head reviewed (on main) | Pins | Open ruling | Model |
|---|---|---|---|---|
| Engine | PR 15 `4544929`, 0.3.40, DSL v0.27, PlayerApi 1.4.0 (`ENGINE-2026-12-12-a1ce72f-review.md`: Treasure and other {T}/sacrifice-this mana sources planned and offered while paying, sacrificed last; casts and activations nothing can pay for refused, a costlier target refused at its prompt; `CancelResponse` on every step of a staged cast or activation; fuzz digest moves, `restore-0.3.39` gives 0.3.39's; before it PR 14 `412767f`, 0.3.39, card text) | — | none open. Carried into the next engine ruling that fits: Play's asks from the 0.1.11 review, a mana-ability flag on `AvailableAction` (Play O-8; replaces the page's auto-pass sentence check) and a signal that a search found nothing (Play O-21, with O-12a; R-9's slice is the natural home); the batch 3 review's L1 (O-48 menace lone blocker) and L2 (restricted and listed mana in planning, Fíli and Kíli; with R-7's rest); the card-text review's N1 (Adventure faces' Oracle in the golden file; Easy Pickings' subject) and N2 (granted-trigger sentence lookup); the Treasure review's N4 (`PLAYER_API.md` §4 "no other sacrifice"), N5 (cancel test for an activation's sources step), N6 (corpus and deck lines in the report); engine O-50 (every legal target for activations now that cancel exists; the offer's `Affordable` for target-dependent reductions) | Opus |
| Compiler | PR 12 `25ce404` (CI and test-tool pinning; `COMPILER-2026-12-12-72ea56d-review.md`; before it PR 11 `a01f63c`) | engine 0.3.37; decks relayed to Play are still `relay/compiler-decks-87975a7/` (PR 11 changed only five unsupported cards' `blocker` text, no status) | none; batch 3's compiler ruling follows the batch 3 engine merge (the side job's order rule is met) | Sonnet-grade |
| Play | PR 12 `18001a7`, play 0.1.11, re-pin part A (`PLAY-2026-12-12-cc4c06b-review.md`: PlayerApi 1.2.0 answers, card text, named searches, Start anyway / Back; auto-pass skips mana abilities, a declared special case until an engine mana-ability flag, Play O-8; agents 1.1.0; before it PR 11 `ffebf17`, 0.1.10, UI-2) | engine 0.3.39, decks `87975a7` | `PLAY-2026-12-12-repin-0.3.39.md` part B, **ready to start** (`relay/engine-player-0.3.40/` from `4544929` is on `main`): re-pins 0.3.40 (play 0.1.12: Back button, "Sacrifice Treasure" wording, refusals shown, agents retry refused targets then cancel, Frodo seed 0 test, zip); first commits `ENGINE-2026-12-12-a1ce72f-review.md` (its "For Play part B" section adds five points: what 1.4.0 gives, the refusal text, the O-50 limit, dropping the auto-pass Treasure exception, the two `HANDOFF.md` fixes) and `PLAY-2026-12-12-cc4c06b-review.md` verbatim, and fixes that review's two `HANDOFF.md` findings (combat preview is not in 1.2.0; O-8's stale version). `PLAY-2026-12-05-bot-v1-step2.md` waits for the combat preview | Opus |

**Engine open items worth knowing (the full list is the engine's `HANDOFF.md`):** O-22 `PlaceOneTrigger` rechecks the intervening "if" at placement. O-23 an A2 order-gate test failed once (0.3.21; it now reports its input and seed). O-24 retire name mode. O-26 616.1f for every event. O-27 computed amounts not yet covered (X costs, "this way", "that much", `triggerObject`, "its controller"). O-28 509.3a "blocks several" unreachable. O-30 a trigger's chosen target uses a second legality path (`TriggerTargetMatches`), safe only while targets are `controller: you`; 301.5c untested because an Equipment creature can't be written yet (multi-type cards). O-31 triggers run one effect (no "if you do" in triggers). O-32 dice results tables and modifiers (706.2–706.3). O-33 the `turn` gate only on damage replacements. O-34 the deathtouch flag outlives the SBA check (704.5h). O-35 615.12 "can't be prevented". O-36 `optional`/`search` through delayed triggers. Also: `Kindred` type missing (compiler finding, milestone 3). O-38 205.1a "becomes a [type]" set form (a `setTypes` node, schema change). New from the 0.3.39 review: O-49 Thorin's trigger counts players only, no battles (310; closes when battles are ruled). New from the 0.3.38 review: O-47 a token gets no entry choices (declared); O-48 a menace attacker is accepted with one blocker when no second creature can block (702.111b, pre-existing; L1). New from the 0.3.33 review: a gone source's deathtouch/lifelink is read only if its printed card is a creature (`DealAbilityDamage`; 702.2b, 702.15b apply to any source; no card wrong yet).
**Reviewer notes on the engine:** (a) a permanent's prevention is told apart from a spell's shield by `ControllerIndex >= 0` (an implicit marker, D63); raise a named field when the replacement path is next touched. (b) closed in 0.3.34: both `dist/` `SHA256SUMS` list `README.md`. (c) The model line in each ruling matters: 0.3.30 was built on Sonnet where Opus was ruled.
**Compiler open items:** its own `HANDOFF.md` (its numbering is separate: compiler O-15 was Force of Savagery and Kongming, closed by the 0.3.31 re-pin; compiler O-23 is the Slow Samurai triage).

##### Next (the current queue only, 1..n; replaced each time, never prepended; done items live in rulings and reports)
The card push (user chose it 2026-12-10, after this efficiency pass): `notes/card-push-plan.md`, six engine batches grouped by feature and ranked by deck cards unlocked. Batches 1 and 2 are done; batch 3's engine half is done.
1. **Play re-pin part B (play 0.1.12, engine 0.3.40)**, ready to start: `PLAY-2026-12-12-repin-0.3.39.md` §6 plus `ENGINE-2026-12-12-a1ce72f-review.md` "For Play part B" (Back button on `Cancelable` prompts, "Sacrifice Treasure" wording, the engine's refusal shown, agents retry refused targets then cancel, Frodo seed 0 Treasure test, the two `HANDOFF.md` fixes, the Windows zip). Closes Play O-15. Then one Play review; the zip reaches the user through the project folder (O-18).
2. **Card batch 3, compiler half:** engine half merged (engine PR 13 `d4d8d32`, 0.3.38, `ENGINE-2026-12-12-8b49347-review.md`; double strike fix and K5 included, R-4 closed). Next: a compiler ruling for the re-pin to 0.3.38 or later (relay `engine-contract-0.3.38`, `engine-checkcard-0.3.38`; 0.3.39 and 0.3.40 changed no card support, so 0.3.38's contract is enough unless the ruling picks the newest) and the batch 3 patterns, then one compiler review. Target 15 of 16 deck cards; Lorehold Archivist waits for batch 5.
3. Batches 4–6 the same way; re-run the plan's script after each compiler merge.
4. **Engine `PlayerApi` combat preview (1.5.0)** (`ENGINE-2026-12-05-c00d5f5.md` § Next slice, D67): unblocks bot v1 step 2. Fits between card batches whenever the user wants bots moved; until then it waits.
5. **Play, after part B (one Play builder at a time):** bot v1 step 2 after item 4 (reviewed as T1 plus ROADMAP milestone 2's finish-line numbers; step 1's per-card role table is a declared special case whose general form is engine ask 5). Engine asks carried: an exiled card's owner in `CardView` (UI-2 finding 2), O-12a, O-8 (mana-ability flag), O-21 (search found nothing). Decks stay `87975a7` until the compiler's batch 3 re-pin. The 0.1.10 and 0.1.11 zips are in the project folder; the user installs by hand (O-18).
6. **Relay housekeeping:** keep only the pinned and next `engine-*` folders and the newest `compiler-decks-*`; delete the rest in the same commit that adds a new one. 2026-12-12 (this review): added `engine-player-0.3.40` from `4544929`, removed `engine-player-0.3.37` (Play pins 0.3.39). `engine-player-0.3.39` goes when Play part B merges. The compiler still pins 0.3.37 (`engine-checkcard-`/`engine-contract-0.3.37`); those go with its batch 3 re-pin, which keeps 0.3.38's (or adds newer).

**Reviewer tooling:** `notes/reviewer-tooling.md` (.NET install, offline restore, checker spot-checks, sweeps, ablations); official card rulings offline: `tools/card_rulings.py` over `relay/rulings/`, Scryfall bulk 2026-11-13, added 2026-12-05).

**R-7 (user, 2026-11-26):** mana abilities during casting (601.2g–h). First part ({T}-only sources tapped while paying, affordable targets) built in 0.3.34 (`deb93ed`, D68); untargeted abilities while paying (F3) built in 0.3.36; sacrifice-self sources (Treasure) built in 0.3.40 (`4544929`, D75; `ENGINE-2026-12-12-a1ce72f-review.md`); still open: other mana abilities mid-payment (a mana cost, discard, life, counters), convoke/improvise/delve, "spend as though". Detail: `notes/parked-r6-r7-r8.md`.

**R-8 (parked, user 2026-11-27):** scenario files the user can write in card names. Detail: `notes/parked-r6-r7-r8.md`.

**R-9 (parked, user 2026-12-12):** prompts should say what the choice does in plain words, not only the rule (the user's screenshot: "Frodo, Determined Hero attacks: you may (603.5)." with Yes/No; the text is the engine's, `EngineOptional.cs` ~69). Keep the rule number showing for now, for bug fixing. Not in UI-2. Rule it after the card-text slice (`ENGINE-2026-12-12-72e517c-card-text.md`), whose effect sentences are the base: an engine slice that puts the effect sentence in every prompt's description (optional effects, targets, triggers), with the rule number kept beside it, then the page shows it.

**R-11 (parked, 2026-12-12, user's security check):** card files have no upper limit on numbers, so a made-up card could ask for billions of tokens and freeze a game. Ruled: no change now, because every card file that reaches a game comes from the compiler (Oracle text) through review. Reopen, with a loader limit that rejects (I15) and a schema minor bump (I13), before any feature loads card files from elsewhere (a user's own card import, outside JSON).

**R-6 and other doc fixes, parked:** folded into whichever batch next edits each file. List: `notes/parked-r6-r7-r8.md`.

##### Open items (reviewer IDs R-n; builders use their own O-n)
- R-5: the machine cross-check that the compiler's "the engine supports this card" verdict agrees with the engine on the compiler's **real output**. **(a) done:** compiler CI runs the engine's own `check-card` (relayed, vendored, .NET 8 in CI) and fails on any disagreement. **(b) first piece done** (engine `f6a4b8c`): engine CI loads and runs `check-card` on every compiled card of the four published decks, so the engine breaking a deck card fails its CI. The rest (precons, corpus) waits for milestone 5.
- R-3: Auras parked (walkthrough `2026-11-20-auras-enchantment.md` reviewed and sound; milestone 3, engine O-21).
- R-4 closed 2026-12-12: token copies apply copied and printed self entries (D71, engine 0.3.38; `ENGINE-2026-12-12-8b49347-review.md`).

##### Interpretations
The list is the engine's `docs/cr/INTERPRETATIONS.md`. Read it there; no copy is kept here.

##### Coverage (compiler `a01f63c`, engine pin 0.3.37)
Compiler side job (PR 11, 2026-12-12): corpus all **2675/32502** (was 2567), precon 90/652 (was 89), own 100/280; deck line unchanged; none lost support. The lines below are from `87975a7`.

**Dain 32/79, Frodo 32/76, Slow Samurai 25/73, Vrondiss 26/77** (was 20, 24, 18, 20: card batch 2, 29 deck cards); across the four decks 97 of 277 distinct non-basic cards. Corpus: all Commander-legal **2567/32502** (was 1914), precon 89/652 (was 68), own 100/280 (was 71); none lost support. 29 corpus cards compile but fail the engine checker's smoke (K3, batch 3) and are not counted.

## 2026-12-17: the Next section before the next-3 list (START §10.8)

#### Next <!-- budget 1900 -->
Order set by the user 2026-12-17 (Second Opinion). Card push: `notes/card-push-plan.md`; batches 1–2 done, batch 3's engine half done.
1. **Card batch 3, compiler half** (Sonnet; ruling next): re-pin to 0.3.38 or later plus the batch 3 patterns. Target 15 of 16 deck cards.
2. **Engine combat preview**, PlayerApi 1.5.0 (Opus: the preview runs damage through the 616.1 replacement default on a copied state; `ENGINE-2026-12-05-c00d5f5.md`, D67). Carries the engine's state-budget ruling.
3. **Play part B with bot v1 step 2, one PR** (Sonnet). Part B's builder finishes at its open PR; it is not reviewed or merged alone. The user asked on 2026-12-17 to start the next bot now, so the same builder goes on, on that branch: **step 2a** (`PLAY-2026-12-17-bot-v1-step2a.md`: bot v1 0.9.0, everything but combat, a declared combat stand-in, no re-pin, Play's state-budget ruling) now; **step 2b** (combat through the preview, the re-pin to the preview's engine, the 1,000-game finish line, from `PLAY-2026-12-05-bot-v1-step2.md`) after item 2. **Review after 2a** (user, 2026-12-17: "Review after 2a"): the part B + 2a PR is reviewed and merged when its CI is green; 2b is its own later PR. No zip until the user asks (user, 2026-12-17).
4. **Batches 4–6**, engine half then compiler half each; model per batch by START §10.1 (batch 4: Opus). The compiler carries its state-budget ruling in item 1.
5. Relay housekeeping: keep only the pinned and next `engine-*` folders and the newest `compiler-decks-*`; `engine-player-0.3.39` goes when item 3 merges, the compiler's 0.3.37 folders with item 1.
Earlier wording of the queue: archive.

## 2026-12-17: replaced when compiler PR 13 merged
- Next 3, item 2 (done): 2. **Compiler: card batch 3, compiler half** (Sonnet; `COMPILER-2026-12-17-batch3.md`, re-pin 0.3.38: the manifest is unchanged through 0.3.40). Goal: 15 of batch 3's 16 deck cards compile on the newest engine, with the compiler's state-budget and skills rulings. Milestone 3, its own lane.
- Coverage before batch 3: Compiler `a01f63c`, engine pin 0.3.37: **Dain 32/79, Frodo 32/76, Slow Samurai 25/73, Vrondiss 26/77**; 97 of 277 distinct non-basic deck cards. Corpus: all Commander-legal **2675/32502**, precon 90/652, own 100/280. Detail: archive.

## 2026-12-17: replaced when Play PR 13 merged
- Heads, Play row: | Play | PR 12 `18001a7`, play 0.1.11 (`PLAY-2026-12-12-cc4c06b-review.md`) | engine 0.3.39, decks `87975a7` | `PLAY-2026-12-12-repin-0.3.39.md` part B (play 0.1.12 on 0.3.40), builder started 2026-12-12, paused on a usage wait until 2026-12-17, nothing pushed to mtg-play yet; stops at its open PR (Next 3); `PLAY-2026-12-05-bot-v1-step2.md` waits for the combat preview |
- Next 3, item 1 (done): 1. **Play: part B + bot v1 step 2a** (Sonnet; `PLAY-2026-12-17-bot-v1-step2a.md`). Goal: bot v1 plays everything but combat, reviewed after 2a. Milestone 2.

## 2026-12-17: replaced when engine PR 16 merged
- Heads, Engine row: | Engine | PR 15 `4544929`, 0.3.40, DSL v0.27, PlayerApi 1.4.0 (`ENGINE-2026-12-12-a1ce72f-review.md`: Treasure pays while casting, refusals, cancel) | — | none. Carried into the next engine ruling that fits: Play O-8 (mana-ability flag), O-21 (search found nothing, with O-12a); batch 3 review L1 (O-48 menace), L2 (restricted mana, Fíli and Kíli); card-text N1, N2; Treasure N4–N6; engine O-50 (full list: archive) |
- Next 3, item 1 before its own ruling: 1. **Play: bot v1 step 2b** (Sonnet; `PLAY-2026-12-05-bot-v1-step2.md`, the combat part left after 2a; starts when item 2 merges; re-pin to engine 0.3.41 and decks `compiler-decks-cfe9a2f`). Goal: bot v1 attacks and blocks with the combat preview and meets the 1,000-game finish line. Finishes milestone 2.
- Next 3, item 2 (done): 2. **Engine: combat preview, PlayerApi 1.5.0** (Opus; `ENGINE-2026-12-17-combat-preview.md`: walkthrough update first, then the build; with asks 1, 2, 4, menace O-48 and O-39; engine 0.3.41). PR 16: walkthrough go-ahead with 3 changes (`ENGINE-2026-12-17-66f51e1-walkthrough-review.md`); build next, then one build review. Goal: the engine answers "what happens if these attack and those block" on a copied state, with the engine's state-budget and skills rulings. Milestone 2.

## 2026-12-17: replaced when Play PR 14 merged (milestone 2's last slice)
- Heads, Play row: | Play | PR 13 `5efc6ed`, play 0.2.0, bot-v1 0.9.0 (`PLAY-2026-12-17-c19d6d8-review.md`: part B + bot step 2a) | engine 0.3.40, decks `87975a7` | step 2b (Next 3); its first commits are the review's follow-ups. Engine finding O-23: an unpayable equip offered again and again, and the commander never a target (bot guard: one equip per Equipment per turn) |
- Next 3 section:
## Next 3 slices <!-- budget 1900 -->
Standing rule: START §10.8 (user, 2026-12-17). Each has a ruling on `main` before a builder is free for it; the list stops at the next milestone's finish, and work stops there for the user.
1. **Play: bot v1 step 2b** (Sonnet; `PLAY-2026-12-17-bot-v1-step2b.md`, with `PLAY-2026-12-05-bot-v1-step2.md` as background; re-pin engine 0.3.41 and decks `compiler-decks-cfe9a2f`). Goal: bot v1 attacks and blocks through the combat preview and wins ≥ 70% of 1,000 games (run split into shards if one CI job would pass 5 hours). Finishes milestone 2.
Item 1 finishes milestone 2, so the list has one item: **stop there for the user.** The engine and compiler builders are free until then (batch 4 needs the user's go). After the user's go: batches 4–6 (milestone 3; batch 4 engine half on Opus). Relay housekeeping: `compiler-decks-87975a7` and `engine-player-0.3.40` go when item 1 merges. No zip until the user asks. Earlier wording: archive.

## 2026-12-17: Next 3 line before the Vrondiss slice
- **Empty: milestone 2's last slice merged (bot step 2b, PR 14). Work stops for the user.** Waiting on the user: (1) count milestone 2 as passed at 69.8% with the miss on record, or one small bot slice on Vrondiss first; (2) go for milestone 3 (card batches 4–6; batch 4's engine half on Opus). No zip until the user asks. Earlier wording: archive.

## 2026-12-17 19:20 UTC, replaced lines (PR 15 merged)
3. Play part B with bot v1 step 2a: merged (PR 13); step 2b merged (PR 14): finish line 69.8%, missed by two games; user chose one Vrondiss bot slice (2026-12-17).
| Play | PR 14 `7866631`, play 0.2.1, bot-v1 1.0.0 (`PLAY-2026-12-17-c4e0168-review.md`: bot step 2b, combat through the preview) | engine 0.3.41, decks `cfe9a2f` | none. Finish line 69.8% (698/1000, 95% 66.9–72.6%) against ≥ 70%: missed by two games; Vrondiss 46%. The user chose one bot slice on the Vrondiss seat before milestone 2 counts (2026-12-17) |
## Next 3 slices <!-- budget 1900 -->
Standing rule: START §10.8 (user, 2026-12-17). Each has a ruling on `main` before a builder is free for it; the list stops at the next milestone's finish, and work stops there for the user.
1. **Play: bot v1.1, the Vrondiss seat** (Sonnet; `PLAY-2026-12-17-bot-v1-vrondiss.md`; user, 2026-12-17: "Do the Vrondiss slice"). Goal: bot v1 wins ≥ 70% of 1,000 fresh games (judging seeds 5000–5999, run once after the bot is final; practice on 2000–2999) by general play rules. Last slice of milestone 2: **stop there for the user.** Then the user decides milestone 2 and the go for milestone 3 (card batches 4–6). No zip until the user asks.

## 2026-12-17 19:35 UTC, replaced lines (milestone 2 audit)
| Engine | PR 16 `6d17f19`, 0.3.41, DSL v0.27, PlayerApi 1.5.0 (`ENGINE-2026-12-17-7535d35-review.md`: combat preview, I24, D67, every "N or more" block minimum) | — | none. Carried into the next engine ruling (after milestone 2, on the user's go): F1 preview fast path; O-40 ten poison; Play O-8 rest, O-21, O-23 (equip loop); compiler: Mox Jasper activateIf in the checker, Sun-Spider extra main phase; L2 (Fíli and Kíli); card-text N1, N2; Treasure N4–N6; O-50 (full list: archive) |
| Compiler | PR 13 `cfe9a2f`, batch 3 (`COMPILER-2026-12-17-b447396-review.md`) | engine 0.3.38, DSL 0.27; decks relayed: `relay/compiler-decks-cfe9a2f/` | none; batch 4's compiler half waits for its engine half (milestone 3, after the user's go). Engine findings from PR 13: Mox Jasper activateIf fails the checker smoke run; Sun-Spider extra main phase (`GoToMainFor`) |
3. Play part B with bot v1 step 2a: merged (PR 13); step 2b merged (PR 14), 69.8%; Vrondiss slice merged (PR 15): **784/1000 = 78.4% on the judging seeds, finish line met.** Milestone 2 waits for the user's audit.
Midweek usage: (user to report). Week lines:

## 2026-12-17 19:40 UTC, replaced Next 3 slices
## Next 3 slices <!-- budget 1900 -->
Standing rule: START §10.8 (user, 2026-12-17). Each has a ruling on `main` before a builder is free for it; the list stops at the next milestone's finish, and work stops there for the user.
None. Milestone 2's last slice is merged (PR 15). Work stops for the user: the user runs an audit, then decides milestone 2 and the go for milestone 3 (plan: `notes/milestone-3-plan.md`). No rulings past milestone 2 until then.

- 2026-12-17 20:40 UTC, Next 3 slices replaced (milestone 3 go):
  1. **Play: finish line on PR open only, state-budget re-vendor** (Sonnet; `PLAY-2026-12-17-finish-line-opened.md`; milestone 2 audit follow-up, not milestone 3). Goal: a reopened PR never re-runs judging seeds; opening it re-runs 5000–5999 once and must give 784/1000 exactly.
  Then stop: milestone 3 (plan `notes/milestone-3-plan.md`, E4 first) waits for the user's go. No rulings past this until then.

- 2026-12-17 21:10 UTC, replaced (Play PR 16 merged; models dropped on Duet):
  Usage this week: (user gives the %). All builder threads ran on Opus; the user tells Sonnet threads "use Sonnet" (2026-12-17). Week lines:
  4. Card batch 4, engine half (Opus: damage replacement).
  | Open ruling (models: START §10.1) |
  | Engine | PR 16 `6d17f19`, 0.3.41, DSL v0.27, PlayerApi 1.5.0 (`ENGINE-2026-12-17-7535d35-review.md`: combat preview, I24, D67, every "N or more" block minimum) | — | none. Carried into the next engine ruling (E4, on the user's go; `notes/milestone-3-plan.md`): O-26 616.1f for non-entry events (in E4's walkthrough; E4's ruling says whether O-13 is in or out); re-vendor `relay/state-budget/` (line-start IDs); F1 preview fast path; O-40 ten poison; Play O-8 rest, O-21, O-23 (equip loop); compiler: Mox Jasper activateIf in the checker, Sun-Spider extra main phase; L2 (Fíli and Kíli); card-text N1, N2; Treasure N4–N6; O-50 (full list: archive) |
  | Play | PR 15 `a395c79`, play 0.2.2, bot-v1 1.1.0, profile default@1.1.0 (`PLAY-2026-12-17-51eea98-review.md`: the Vrondiss seat, three general combat rules) | engine 0.3.41, decks `cfe9a2f` | none. Finish line met on fresh seeds 5000–5999, run once: 784/1000 (95% 75.7–80.8%); Vrondiss 61.2%. Milestone 2 done on the reviewer's side; the user runs an audit before milestone 3 |
  Milestone 3 go: user, 2026-12-17 20:28 UTC. A thread on another model than its slice's is named to the user.
  1. **Play: finish line on PR open only, state-budget re-vendor** (**Sonnet**; `PLAY-2026-12-17-finish-line-opened.md`). Goal: judging seeds run only on PR open; 784/1000 exactly.
  2. **E4, engine batch 4** (**Opus**; `ENGINE-2026-12-17-batch4.md`; walkthrough first). Goal: 19 cards: damage replacement, attack and cast limits.
  3. **C4, compiler batch 4** (**Sonnet**; ruling after E4 merges). Goal: re-pin; batch-4 cards compile as supported.
  Then E5 (**Opus**, O-27).

- 2026-12-18 00:50 UTC, Next 3 items 2-3 replaced (W1 added):
  2. **C4, compiler batch 4** (ruling after E4 merges). Goal: re-pin; batch-4 cards compile as supported.
  3. **E5, engine batch 5** (ruling after E4 merges; walkthrough first). Goal: computed amounts (O-27), "if you do"; adds The Reaver Cleaver.

- 2026-12-23 02:20 UTC, replaced (fast run; E7a, E7b, C8a, P6 rulings written):
  relay `engine-contract-0.3.46/`+`0.3.51/`, `engine-checkcard-0.3.46/`+`0.3.51/`, `engine-player-0.3.52/` | none; next engine slice E7a, ruling from a fresh triage, carries F1, F2. Carried:
  | none; batch 8 waits for the engine slice (asks: `notes/engine-asks-batch7.md`). |
  | none. Next Play slice P6 (milestone 3 plan) |
  The coordinator starts each thread on its ruling's model; none named: ask the user (`notes/claude-code-briefs.md`). No PR open: write the next ruling.
  1. **Play P6** (Sonnet, here): decisions in `ENGINE-2026-12-19-e6dc897-review.md` "Next ruling" (re-pin engine 0.3.52 + decks `6932ea9`, bot scry rule, bot-v1 1.2.0, judging seeds 6000–6999, UI-3). Ready.
  2. **E7a** (engine): ruling to write from a fresh triage (`notes/engine-asks-batch7.md`); carries E6c F1, F2. Opus parts run in Duet (START §7.8).
  3. **Compiler batch 8**: after E7a; re-pin to the then-current engine, re-rank from `card-status.tsv`.
  One line per slice (START §10.11): id; build/review models; sessions build+review+fix; commits planning/status vs code.

- 2026-12-23 22:10 UTC, replaced (user's rules until milestone 3 is done or January 3):
  Fast run until 2026-12-24 04:00 UTC <!-- budget 1900 -->
  User, 2026-12-23 (Wednesday 9 PM the user's time). These win over START and the plan until then; then delete this section (running slices continue; no new Opus slice here).
  - The coordinator starts every thread on its ruling's model. Opus slices run here too (START §7.8 paused). Fresh thread per build, review and fix; quiet tests; builders never merge. Resume open slices unasked after a 5-hour limit.
  - User 08:03: finish before starting: P6, E8a, E8b, C8b. Context cap 300k engine builders, 150k all others (no fallback).
  - User 08:15: check the last CI run before a PR, name failing tests in PR and report. Each engine slice adds its cards to the random-game pool, checked as played. E8a merges first; E8b merges `main` in, reruns both slices' tests, full CI; its review reads the conflict fixes. No new engine pair until both are in.
  - Priority engine, Play, compiler; a compiler half follows each engine merge without holding the next engine ruling.
  - **Engine pair:** two builders on different areas. The second leaves version, docs, schema, contract and dist alone, notes what's left in commits, and opens its PR after the first merges and it has merged `main` in.
  - With no pair, the next engine builder branches from the open PR's head. Walkthroughs are written while the previous slice builds.
  - One final push per engine slice; safety pushes about hourly with `[skip ci]`.
  - Review starts when the PR opens; merge needs approval and green CI on the head. **One review at a time does the last step** (merge, review file, relay, this file, next ruling): fetch, rebase, `state_budget.py`. Findings that don't block go into the next ruling.
  - Each merged slice: one line in `notes/slice-costs.md`, in the review's commit.
  - At the end, tell the user: slices merged, deck lines before (46/50/37/48) and after, what is unfinished.

## Moved 2026-12-24 (from "Next 3 slices")
User agreed: "first equip each turn" counts earlier equips; Kíli with Bifur draws one; Sword of Hours compares one roll with all damage; Puzzlebox adds up its dice.

## 2026-12-24 closed IDs
- R-3: closed 2026-12-24 (Auras, D98).
- R-4: closed 2026-12-12 (D71, engine 0.3.38).
- R-12: closed 2026-12-24 by the user (the code map stays; the token comparison stops).

## 2026-12-25 sixteen-cards trim

## This week <!-- budget 1000 -->
Credit: START §10. Week 2026-12-16 (Wednesday evening reset) to 12-23. Target, in order (drop from the bottom if more than half the credit is gone with less than half done):
1. Card batch 3, compiler half: merged 2026-12-17 (PR 13).
2. Engine combat preview, 1.5.0: merged 2026-12-17 (PR 16).
3. Play bot v1 (PRs 13–15): **784/1000, seeds 5000–5999. Milestone 2 passed** (user's audit, 2026-12-17).
4. Batch 4: engine `af50d1e`, compiler `1f40293` (14 of 17), 2026-12-18.
5. Batch 5: compiler PR 15 `20000a5`; E6a parts 1–4, engine PRs 22–25 (last `4d54f60`, 0.3.50). 6a done; E6b PR 27 (0.3.51).
Week lines:
- to 2026-12-19: 16 builder PRs merged (engine 8, compiler 4, Play 4); usage not reported yet; milestone 3: about 18 slices left (12–24).
- to 2026-12-16: 31 builder PRs merged (engine 12, compiler 9, Play 10); credit all gone in under three days (about $22 per slice); Dain 16→32, Frodo 14→32, Samurai 15→25, Vrondiss 17→26.

**Next compiler slice: pin `0.3.76/` (freezes v0.46): Helm, Cadric, Ironfoot, Vigilantes, Glóin, Mauler, Rhythm, Sensei, 2 planeswalkers, Slash, Druid, Barbarian, Rift, Forge, Bridge. 
| Compiler | PR 28 `8bfadfb` (merge `4a70f08`), C13 (`COMPILER-2026-12-25-8bfadfb-review.md`) | engine 0.3.69, DSL 0.45; relay `compiler-decks-8bfadfb/` (needs engine 0.3.69+), `compiler-card-status-8bfadfb/` | none; next: Helm, Cadric, the two C13 test gaps |
| Play | PR 22 `93ca41d` (merge `f078d3c`), play 0.7.0, the test build (`PLAY-2026-12-25-93ca41d-review.md`); bot-v1 1.4.1, finish line met: 940/1,000 (seeds 11000-11999) | engine 0.3.70, decks `8bfadfb` (279/305) | none; next: the user's findings; O-30 (suite 2 h) |
Play test build merged (PR 22, 2026-12-25); the next compiler slice is unblocked.

## 2026-12-25 sixteen-cards Play ruling

2. Play: re-pin with the `notes/play-*.md` those cards need; also the reload after New game, the unlogged empty search, the badly worded choices.
| Play | PR 22 `93ca41d` (merge `f078d3c`), play 0.7.0, the test build (`PLAY-2026-12-25-93ca41d-review.md`); bot-v1 1.4.1, finish line met: 940/1,000 (seeds 11000-11999) | engine 0.3.70, decks `8bfadfb` (279/305) | none yet; next: the user's findings first, then the re-pin after C14, with O-30 (suite 2 h) |
- R-9 (parked): prompts say what the choice does in plain words; after the card-text base.

2026-12-26 trim, from "Heads and open rulings": Last merges and every reviewer PR up to 64: archive. Standing process (branches, PRs, the review thread merges, one review per batch, no builds to the user's PC until asked, .NET 10): START §2–§3 and archive.

## 2026-12-27 trim (milestone 4): the whole status as it stood at `fb8d046`

**What it's for (user, 2026-11-28):** play a game of Commander against AI bots, and have a bot play the user's decks against other bots to build a dataset that informs upgrades, downgrades and sidegrades (full quote: archive). Milestones: `ROADMAP.md`; every ruling names the item it advances. Milestone 3 plan (active since the go; estimate re-run 2026-12-19): `notes/milestone-3-plan.md`.

**Goal (user, 2026-11-27): a universal Commander rules engine that plays any card, because nothing is hard-coded.** The four decks order the work, never the scope; every mechanic is built as the general rule. Work order: `notes/universal-build-order.md`; the engine's block map is its `docs/BLOCK_MAP.md`. Special cases to generalise when next touched: `eachCreatureOpponentsControl`, `targetArtifactOrCreatureYouControl`, `targetArtifactOrCreature` (E6b), `firstMainPhase` (detail: archive).

**Engine (user, 2026-12-25 23:46 UTC; over START §7.8): while Duet is paused, this project (MtG Builder) builds and reviews it,** one slice at a time. **Mark a slice taken in "Next 3 slices" before starting; never build one marked taken.** Its review thread merges, then puts review record, `relay/` version, engine row and cost line in one PR.

#### This week <!-- budget 1000 -->
**Order (user, 2026-12-25 18:48 UTC; replaces the 12-24 order and its "start nothing else" limit, now lifted):** **no usage is held back (user, 23:46 UTC: the "keep 20%" limit is lifted);** only don't start a slice a limit would cut off midway. **Bugs the user reports from the test build come before all of this.** Don't stop between steps to ask.
1. Compiler: all 16 waiting deck cards on engine 0.3.76: merged (C14a, C14b), C15 (Crown, Leonardo, Mask check) and C16 (Strionic, Wyll's). C17 (Chaos Dragon) and C18 (Yojimbo, Lorehold Archivist): merged; 303 of 305.
2. Play 0.10.0, the finished-decks build: merged (PR 26). Next: the user's test round, fix what it finds, then friends.

#### Until milestone 3 is done or January 3 <!-- budget 1750 -->
User, 2026-12-23 22:06 UTC; replaces the fast run and wins over START (§7.7 cap, §7.8 paused).
- **Sessions:** cap 300k for every thread, a ceiling, not a target. One build session per slice, two at most, never one per card; it ends when the slice is pushed. One session per ruling, one per walkthrough review, a fresh thread per review. Big steps, quiet tests, no CI polling. Resume open slices unasked after a 5-hour limit.
- **Walkthrough** only for casting, replacement, layers, copy, pause/resume or a new decision type.
- **Slices:** about 10 deck cards per engine slice, by area; next ruling ready before the PR opens; pairs only in separate areas. One compiler slice and re-pin per two engine slices. No long-tail, cleanup or process slices unless something is broken.
- The 21 deck cards once in no plan (blockers: `ENGINE-2026-12-24-cast-while-resolving.md`), the "last" ones too: order in "Next 3 slices".
- **Tests:** builders run what they changed; CI runs all. Engine CI: random games in four jobs, PlayerSurfaceTests in its own, each test in exactly one job; pull requests and `main` only. Compiler and Play: same triggers with their next slice.
- **Merge:** approval and a green pull_request run at the head; a red `main` is fixed first. One review at a time does the last step; one cost line per slice, with sessions.
- Engine order: "Next 3 slices".
- At the end: finish check (only the two banding lands replaced, listed under "Known problems" in the game), then one Play slice re-pins and makes a Windows build for the user.

#### Four targets <!-- budget 900 -->
- **Four targets (user, 2026-12-24 06:30 UTC):** (1) E10 speed step done near 0.66 ms per action, then engine CI under 20 min with all 1,000 games. (2) One build and one review session per slice; cost lines give sessions, deck cards, mistakes found in review or after merge; trial of three slices from C9a, no other process change meanwhile. (3) A script plays each newly supported deck card and checks its text: build into the next compiler slice. (4) Small Play slice beside card work: packaged app played on real Windows as a `verify` skill; after E10 and C9a merge, an early self-contained build with the list of unsupported deck cards and a bug report saving seed and log.
- New rulings: goal, how we know it's done, hard limits; Magic rules and shared engine/compiler points exact. Existing rulings stand until milestone 3 is done.

#### Heads and open rulings <!-- budget 1850 -->
Last merges, reviewer PRs up to 64: archive. Standing process: START §2–§3.

| Repo | Head reviewed (on main) | Pins | Open ruling |
|---|---|---|---|
| Engine | PR 61 (merge `2ad30d9`, CI only); code PR 60 `8702aaa`, 0.3.83, **DSL v0.49** (v0.48 frozen), PlayerApi 1.36.0 (`ENGINE-2026-12-26-8702aaa-review.md`; for Play also `…-04f02ec-review.md`, `…-e79fe5b-review.md`). **v0.46 is frozen as `0.3.76/` ships it (C14's pin).** Play, in `notes/`: `play-goad.md` before Glóin, `play-hidden-cards.md` before the Bridge (or games end), `play-planeswalkers.md`, `play-classes.md`, `play-ordering-names.md`, `play-sneak.md` | relay `engine-contract-` and `engine-checkcard-` `0.3.52/`, `0.3.56/`, `0.3.58/`, `0.3.60/` to `0.3.67/`, `0.3.69/` to `0.3.83/`; `engine-player-` the same without `0.3.56/`, `0.3.58/` | none. Carried: O-40, O-21, L2, O-53 (D84), O-56 (named counters, "lose" keywords), O-81 to O-86; asks: a search event, and ordering cards that reach a graveyard at once (404.3) (`PLAY-2026-12-26-7dfda3b-review.md`), `notes/engine-asks-batch5.md`, `notes/engine-asks-batch7.md` (destroy/exile artifact or enchantment, 28 cards). |
| Compiler | PR 35 (merge `298f6de`, CI only); code PR 34 `7a132b7` (merge `af253b9`), C18 (`COMPILER-2026-12-26-7a132b7-review.md`) | engine 0.3.82, DSL 0.49; relay `compiler-decks-af253b9/`, `compiler-card-status-af253b9/` | none. The next slice pins 0.3.83 (Battle-Mad Ronin) |
| Play | PR 27 (merge `32d2281`, CI only); code PR 26 `9f3f5ed` (merge `ecb952a`), play 0.10.0 (`PLAY-2026-12-26-9f3f5ed-review.md`); bot-v1 finish line 929/1000 (seeds 14000-14999) | engine 0.3.83, decks `af253b9` (303/305) | none; the user's findings come first. Carried: O-33 (bot can think up to a minute on huge boards) |

#### Next 3 slices <!-- budget 2050 -->
**Engine order (user, 12-25 19:04 and 23:46 UTC),** Opus/Opus; (deck lines); reasons: `notes/engine-order.md`:
8. **Crown of Gondor**, **Leonardo** (2): merged and counted (C15).
9. The slow big boards, Mask of Memory (0): merged (engine PR 55, 0.3.78).
10. Strionic Resonator, Wyll's Reversal (2): merged (engine PR 56, 0.3.79). Counted (C16).
10b. Chaos Dragon (1), the wording of 40 cards: merged (engine PR 57, 0.3.80). Counted (C17).
11. Sagas, Summon: Yojimbo (1): merged (engine PR 58, 0.3.81). Counted (C18).
12. Lorehold Archivist (1): merged (engine PR 59, 0.3.82). Counted (C18).
13. Klauth's Will froze the game on a big mana board (0): merged (engine PR 60, 0.3.83). **No engine slice is open.**
Each ruling is written before the slice ahead of it merges.
Limits (user): one engine slice at a time; no supported card lost; no slowdown; none started that a limit would cut off midway (lately $26-35 each).
**Finish line (user, 12-25):** 303 of 305 (`ROADMAP.md` 3). Mountain Stronghold and Cathedral of Serra stay basic lands; banding is long tail.
**Milestone 3 met** (play 0.10.0, 12-26): 303 of 305, 1000 games ended, both lands listed. Left: user's test, fixes, friends.

Reviewer IDs R-n; builders O-n in `HANDOFF.md`. Closed and older: archive.
- R-5: engine checks compiler verdicts: (a) done; (b) four decks done, rest at milestone 5.
- R-6, doc fixes (parked): with the next edit of each file (`notes/parked-r6-r7-r8.md`).
- R-7: mana abilities during casting, still open: other costs mid-payment, delve, "spend as though" (`notes/parked-r6-r7-r8.md`).
- R-8 (parked): scenario files in card names (`notes/parked-r6-r7-r8.md`).
- R-9: prompts say what the choice does in plain words; in `PLAY-2026-12-25-sixteen-cards.md`.
- R-11 (parked): no upper limit on card-file numbers; reopen before loading card files not from the compiler.
CR readings: engine `docs/cr/INTERPRETATIONS.md`. Tooling: `notes/reviewer-tooling.md`.

#### Coverage <!-- budget 350 -->
Compiler `af253b9`, engine pin 0.3.82 (Play: 0.3.83): **Dain 77/79, Frodo 76/76, Slow Samurai 73/73, Vrondiss 77/77** (303/305, the finish line). Corpus: all Commander-legal **4527/32502**, precon 175/652, own 278/280. Detail: archive.

#### Slice log <!-- budget 400 -->
From 2026-12-23: one line per slice in `notes/slice-costs.md`. Before that:
- C7 batch 7 (compiler PR 18): Sonnet/Sonnet; 1+1+0; 2 planning/status (ruling, report+HANDOFF) vs 2 code.
- E6c (engine PR 28): Sonnet/Opus; 2+1+0; 4 planning/status vs 2 code. Usage %: user adds.


## 2026-12-31: R-13 closed (engine 0.3.88, D123, PR 69)

- R-13 (low; the user, 2026-12-31): with the next engine slice that touches attacking, never its own slice: a forced attacker must take a free attack left on The Eternal Wanderer (engine O-84). Rule and both tests: `rulings/engine/archive/ENGINE-2026-12-26-d9b886c-review.md`.

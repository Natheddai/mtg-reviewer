# Reviewer status (State; replaced, not appended) <!-- budget total=10000 preamble=1500 -->

Layout and budgets: START §10.3; CI `state-budget` checks them. Older text: `notes/status-archive.md` (block "2026-12-17 trim" holds this file as it stood at `0fcf1ad`).

**What it's for (user, 2026-11-28):** play a game of Commander against AI bots, and have a bot play the user's decks against other bots to build a dataset that informs upgrades, downgrades and sidegrades (full quote: archive). Milestones: `ROADMAP.md`; every ruling names the item it advances. Milestone 3 plan (active since the go; estimate re-run 2026-12-19): `notes/milestone-3-plan.md`.

**Goal (user, 2026-11-27): a universal Commander rules engine that plays any card, because nothing is hard-coded.** The four decks order the work, never the scope; every mechanic is built as the general rule. Work order: `notes/universal-build-order.md`; the engine's block map is its `docs/BLOCK_MAP.md`. Special cases to generalise when next touched: `eachCreatureOpponentsControl`, `targetArtifactOrCreatureYouControl`, `targetArtifactOrCreature` (E6b), `firstMainPhase` (detail: archive).

**Engine is Duet's (user, 12-24; over START §7.8):** from E10 it builds, reviews, merges. After each merge its review thread puts review record, new `relay/` version, engine row and cost line in one PR. Duet writes new or changed engine rulings; this project picks cards, order. No thread reviews its own slice. Duet edits only engine parts here.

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

## Until milestone 3 is done or January 3 <!-- budget 1900 -->
User, 2026-12-23 22:06 UTC; replaces the fast run and wins over START (§7.7 cap, §7.8 paused).
- **Sessions:** cap 300k for every thread, a ceiling, not a target. One build session per slice, two at most, never one per card; it ends when the slice is pushed. One session per ruling, one per walkthrough review, a fresh thread per review. Big steps, quiet tests, no CI polling. Resume open slices unasked after a 5-hour limit.
- **Walkthrough** only for casting, replacement, layers, copy, pause/resume or a new decision type.
- **Slices:** about 10 deck cards per engine slice, by area; next ruling ready before the PR opens; pairs only in separate areas. One compiler slice and re-pin per two engine slices. No long-tail, cleanup or process slices unless something is broken.
- 21 deck cards are in no plan: list, blockers and groups in `ENGINE-2026-12-24-cast-while-resolving.md`. Last: Barbarian Class, Summon: Yojimbo, Crown of Gondor, The Eternal Wanderer, The Wandering Emperor, Lorehold Archivist, Leonardo.
- **Tests:** builders run what they changed; CI runs all. Engine CI: random games in four jobs, PlayerSurfaceTests in its own, each test in exactly one job; pull requests and `main` only. Compiler and Play: same triggers with their next slice.
- **Merge:** approval and a green pull_request run at the head; a red `main` is fixed first. One review at a time does the last step; one cost line per slice, with sessions.
- Duet's order: "Next 3 slices" (user, 12-24). Duet never waits for a plan.
- At the end: finish check, then one Play slice re-pins and makes a Windows build for the user.

## Four targets <!-- budget 900 -->
- **Four targets (user, 2026-12-24 06:30 UTC):** (1) E10 speed step done near 0.66 ms per action, then engine CI under 20 min with all 1,000 games. (2) One build and one review session per slice; cost lines give sessions, deck cards, mistakes found in review or after merge; trial of three slices from C9a, no other process change meanwhile. (3) A script plays each newly supported deck card and checks its text: build into the next compiler slice. (4) Small Play slice beside card work: packaged app played on real Windows as a `verify` skill; after E10 and C9a merge, an early self-contained build with the list of unsupported deck cards and a bug report saving seed and log.
- New rulings: goal, how we know it's done, hard limits; Magic rules and shared engine/compiler points exact. Existing rulings stand until milestone 3 is done.

## Heads and open rulings <!-- budget 1850 -->
Last merges and every reviewer PR up to 64: archive. Standing process (branches, PRs, the review thread merges, one review per batch, no builds to the user's PC until asked, .NET 10): START §2–§3 and archive.

| Repo | Head reviewed (on main) | Pins | Open ruling |
|---|---|---|---|
| Engine | PR 43 `a3be3f9` (merge `e047260`), casting while resolving and the Annex fix, 0.3.66, **DSL v0.44 (open; v0.43 frozen, last in `0.3.65/`; pinning `0.3.66/` freezes v0.44)**, PlayerApi 1.22.0 (`ENGINE-2026-12-24-a3be3f9-review.md`). **Waiting: 17 cards for v0.43, 2 for v0.44 (Expertise, Buster Sword); no `7a002ab` card changes verdict. O-28 fixed. Known fault: the suggested attack payment can take a player to 0 life (Norn's Annex; Play's bots use it)** | relay `engine-contract-` and `engine-checkcard-` `0.3.52/`, `0.3.56/`, `0.3.58/`, `0.3.60/` to `0.3.66/`; `engine-player-` `0.3.52/`, `0.3.60/` to `0.3.66/` | `ENGINE-2026-12-24-left-over-cards.md` (order: "Next 3 slices"). Carried: O-40, O-21, L2, O-52 (Mask), O-53 (D84), O-56 (named counters, "lose" keywords), O-69 (slow big boards); asks `notes/engine-asks-batch5.md`, `notes/engine-asks-batch7.md`. |
| Compiler | PR 25 `7a002ab` (merge `2cf6482`), C10 (`COMPILER-2026-12-24-7a002ab-review.md`) | engine 0.3.60, DSL 0.42; relay `compiler-decks-7a002ab/`, `compiler-card-status-7a002ab/` | `COMPILER-2026-12-24-c11-v043.md`, Sonnet/Sonnet: the 17 cards and Balin; pins 0.3.65 or newer, which freezes v0.43. |
| Play | PR 19 `89b491c` (merge `cb80173`), play 0.4.1, the Windows zip played by clicking on a Windows runner (`verify` skill) (`PLAY-2026-12-24-89b491c-review.md`); bot unchanged, **839/1000** | engine 0.3.52, decks `6932ea9` | none; re-pin and early build being built; that review's R1–R6 and hand-below-the-fold are for it |

## Next 3 slices <!-- budget 1900 -->
**Duet's engine order (user, 12-24);** Duet builds, reviews, merges. The Annex fix and casting while resolving are merged. Next (Opus/Opus), plans in `ENGINE-2026-12-24-left-over-cards.md`:
1. **Left-over cards 1** (6 deck lines): first the suggested attack payment; Winds of Abandon, Kentaro, Prismatic Strands, Konda's Banner, Banner of Kinship.
2. **Left-over cards 2** (4 lines): Klauth, Crucible of the Spirit Dragon, Depala, Mystic Forge.
3. **Token copies** (Helm of the Host, Cadric): no ruling yet; slice 1's reviewer writes it.
Then the **small separate shapes** of the casting ruling. Not in the order: Banishing Slash, Underdark Rift, Mosswort Bridge.
Play (O-28): re-pin to `engine-player-0.3.66/`, full finish line on fresh seeds, complete before the 275-card build.
Compiler, Play: trim routine with their next slice.
R-12: tokens a slice, E9a/E9b against the next two; drop the map if no help.
Agreed readings (12-23): archive. After that: `notes/milestone-3-plan.md` "Regrouped 2026-12-23".

Reviewer IDs R-n; builders O-n in `HANDOFF.md`. Closed and older: archive.
- R-5: engine checks compiler verdicts: (a) done; (b) four decks done, rest at milestone 5.
- R-6, doc fixes (parked): with the next edit of each file (`notes/parked-r6-r7-r8.md`).
- R-7: mana abilities during casting: {T}-only (0.3.34), untargeted (0.3.36), sacrifice-self (0.3.40), convoke and improvise (0.3.63) done; still open: other costs mid-payment, delve, "spend as though" (`notes/parked-r6-r7-r8.md`).
- R-8 (parked): scenario files in card names (`notes/parked-r6-r7-r8.md`).
- R-9 (parked): prompts say what the choice does in plain words; after the card-text base.
- R-11 (parked): no upper limit on card-file numbers; reopen before loading card files not from the compiler.
CR readings: engine `docs/cr/INTERPRETATIONS.md`. Tooling: `notes/reviewer-tooling.md`.

## Coverage <!-- budget 350 -->
Compiler `7a002ab`, engine pin 0.3.60: **Dain 69/79, Frodo 65/76, Slow Samurai 59/73, Vrondiss 57/77**. Corpus: all Commander-legal **4290/32502**, precon 157/652, own 228/280. Detail: archive.

## Slice log <!-- budget 400 -->
From 2026-12-23: one line per slice in `notes/slice-costs.md`. Before that:
- C7 batch 7 (compiler PR 18): Sonnet/Sonnet; 1+1+0; 2 planning/status (ruling, report+HANDOFF) vs 2 code.
- E6c (engine PR 28): Sonnet/Opus; 2+1+0; 4 planning/status vs 2 code. Usage %: user adds.

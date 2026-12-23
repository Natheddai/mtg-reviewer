# Reviewer status (State; replaced, not appended) <!-- budget total=10000 preamble=1500 -->

Layout and budgets: START §10.3; CI `state-budget` checks them. Older text: `notes/status-archive.md` (block "2026-12-17 trim" holds this file as it stood at `0fcf1ad`).

**What it's for (user, 2026-11-28):** play a game of Commander against AI bots, and have a bot play the user's decks against other bots to build a dataset that informs upgrades, downgrades and sidegrades (full quote: archive). Milestones: `ROADMAP.md`; every ruling names the item it advances. Milestone 3 plan (active since the go; estimate re-run 2026-12-19): `notes/milestone-3-plan.md`.

**Goal (user, 2026-11-27): a universal Commander rules engine that plays any card, because nothing is hard-coded.** The four decks order the work, never the scope; every mechanic is built as the general rule. Work order: `notes/universal-build-order.md`; the engine's block map is its `docs/BLOCK_MAP.md`. Special cases to generalise when next touched: `eachCreatureOpponentsControl`, `targetArtifactOrCreatureYouControl`, `targetArtifactOrCreature` (E6b), `firstMainPhase` (detail: archive).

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
- 61 deck cards are in no slice. Last: Barbarian Class, Summon: Yojimbo, Crown of Gondor, The Eternal Wanderer, The Wandering Emperor, Lorehold Archivist.
- **Tests:** builders run what they changed; CI runs all. Engine CI (with E9b): random games in four jobs (`63c0775`), PlayerSurfaceTests in its own, each test in exactly one job; runs on pull requests and `main` only. Compiler and Play: same triggers with their next slice.
- **Merge:** approval and a green pull_request run at the head; a red `main` is fixed first. One review at a time does the last step; one cost line per slice, with sessions.
- Opus slices run in Builder; past 85% weekly usage, tell the user before another engine slice (Duet is the backup).
- Order now: E9b; nothing new before it.
- At the end: finish check, then one Play slice re-pins and makes a Windows build for the user.

## Heads and open rulings <!-- budget 2400 -->
Last merges and every reviewer PR up to 64: archive. Standing process (branches, PRs, the review thread merges, one review per batch, no builds to the user's PC until asked, .NET 10): START §2–§3 and archive.

| Repo | Head reviewed (on main) | Pins | Open ruling |
|---|---|---|---|
| Engine | PR 33 `930f6dc` (merge `c4383a6`), E9a (equip and casting costs, 7 deck cards), 0.3.57, DSL v0.40, PlayerApi 1.13.0 (`ENGINE-2026-12-23-930f6dc-review.md`, Opus). To E9b: `notes/e9b-carried-from-e9a.md`. To the next engine ruling: findings 3-7 of `ENGINE-2026-12-23-88f85e1-review.md`, 3, 4, 6 of `ENGINE-2026-12-23-b87e790-review.md`, F1 of `ENGINE-2026-12-23-f4da175-review.md` | relay `engine-contract-` and `engine-checkcard-` `0.3.52/`, `0.3.53/`, `0.3.54/`, `0.3.55/`, `0.3.56/`, `0.3.57/`; `engine-player-0.3.52/` | `ENGINE-2026-12-23-e9b-triggers-mass-effects.md`, being built. Carried: O-40, O-21, L2, O-52 (Mask), O-53 (D84), O-55 (Path of Ancestry), O-56 (named counters, "lose" keywords); asks `notes/engine-asks-batch5.md`, `notes/engine-asks-batch7.md`. |
| Compiler | PR 23 `d1d23a8` (merge `3d85202`), C8e (`COMPILER-2026-12-23-d1d23a8-review.md`; findings 1–4 to C9) | engine 0.3.56, DSL 0.39; relay `compiler-decks-d1d23a8/`, `compiler-card-status-d1d23a8/` | none until E9b merges |
| Play | PR 17 `314437b` (merge `26de69d`), P6, play 0.3.0 (`PLAY-2026-12-23-314437b-review.md`: **839/1000**, seeds 6000–6999), bot-v1 1.2.0 | engine 0.3.52, decks `6932ea9` | none; carried F1–F3 of that review |

## Next 3 slices <!-- budget 1900 -->
Standing rule: START §10.8.
Milestone 3 go: 2026-12-17 20:28 UTC.
1. **E9b** (engine, Opus/Opus): merges `main` in, then PR.
2. **C9** (compiler, Sonnet/Sonnet): after E9b merges, one re-pin for E9a and E9b, 13 deck cards. Draft `c9a-repin-0.3.57`, widened by the E9b review.
**Known rules gap, ward**: the engine charges ward as a cost (D29). It must trigger, be paid as it resolves (702.21a, 605.3a), and never limit targets. Own slice after E9b: `notes/ward-gap.md`.
User agreed: "first equip each turn" counts earlier equips; Kíli with Bifur draws one.
After that: `notes/milestone-3-plan.md` "Regrouped 2026-12-23".

Reviewer IDs R-n; builders keep O-n in their `HANDOFF.md` (engine items worth knowing, reviewer notes (a)–(c): archive).
- R-3: Auras parked (walkthrough reviewed and sound; milestone 3, engine O-21).
- R-4: closed 2026-12-12 (D71, engine 0.3.38).
- R-5: compiler verdicts checked against the engine: (a) done in compiler CI; (b) first piece done (engine CI checks the four decks); the rest waits for milestone 5.
- R-6 and other doc fixes, parked: folded into whichever batch next edits each file (`notes/parked-r6-r7-r8.md`).
- R-7: mana abilities during casting: {T}-only (0.3.34), untargeted (0.3.36), sacrifice-self (0.3.40) done; still open: other costs mid-payment, convoke/improvise/delve, "spend as though" (`notes/parked-r6-r7-r8.md`).
- R-8 (parked): scenario files in card names (`notes/parked-r6-r7-r8.md`).
- R-9 (parked): prompts say what the choice does in plain words; rule after the card-text base (archive).
- R-11 (parked): no upper limit on card-file numbers; reopen before any feature loads card files from outside the compiler (archive).
Interpretations: engine `docs/cr/INTERPRETATIONS.md`. Tooling: `notes/reviewer-tooling.md`.

## Coverage <!-- budget 700 -->
Compiler `d1d23a8`, engine pin 0.3.56: **Dain 61/79, Frodo 62/76, Slow Samurai 51/73, Vrondiss 53/77**. Corpus: all Commander-legal **4244/32502**, precon 154/652, own 205/280. Detail: archive.

## Slice log <!-- budget 600 -->
From 2026-12-23: one line per slice in `notes/slice-costs.md`. Before that:
- C7 batch 7 (compiler PR 18): Sonnet/Sonnet; 1+1+0; 2 planning/status (ruling, report+HANDOFF) vs 2 code.
- E6c (engine PR 28): Sonnet/Opus; 2+1+0; 4 planning/status vs 2 code. Usage %: user adds.

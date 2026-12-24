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
- Duet's order: E10, then ward, modes, {X}, convoke, Auras, play from exile, casting while resolving.
- At the end: finish check, then one Play slice re-pins and makes a Windows build for the user.

## Four targets <!-- budget 900 -->
- **Four targets (user, 2026-12-24 06:30 UTC):** (1) E10 speed step done near 0.66 ms per action, then engine CI under 20 min with all 1,000 games. (2) One build and one review session per slice; cost lines give sessions, deck cards, mistakes found in review or after merge; trial of three slices from C9a, no other process change meanwhile. (3) A script plays each newly supported deck card and checks its text: build into the next compiler slice. (4) Small Play slice beside card work: packaged app played on real Windows as a `verify` skill; after E10 and C9a merge, an early self-contained build with the list of unsupported deck cards and a bug report saving seed and log.
- New rulings: goal, how we know it's done, hard limits; Magic rules and shared engine/compiler points exact. Existing rulings stand until milestone 3 is done.

## Heads and open rulings <!-- budget 1850 -->
Last merges and every reviewer PR up to 64: archive. Standing process (branches, PRs, the review thread merges, one review per batch, no builds to the user's PC until asked, .NET 10): START §2–§3 and archive.

| Repo | Head reviewed (on main) | Pins | Open ruling |
|---|---|---|---|
| Engine | PR 35 `cbe54f5` (merge `943064d`), code map and shorter routine (`ENGINE-2026-12-24-cbe54f5-review.md`); before it PR 34 E9b (`9ddf0c8`), 0.3.58, DSL v0.41 (frozen), PlayerApi 1.14.0 | relay `engine-contract-` and `engine-checkcard-` `0.3.52/`, `0.3.56/`, `0.3.58/`; `engine-player-0.3.52/` | `ENGINE-2026-12-23-e10-mana-dice-counts.md`, in Duet, PR 36; has the open E7a-E9b findings. Then `ENGINE-2026-12-24-ward-trigger.md`, `ENGINE-2026-12-24-modes-cast-choices.md`, `ENGINE-2026-12-24-x-costs.md`, `ENGINE-2026-12-24-convoke.md`, `ENGINE-2026-12-24-auras.md`, `ENGINE-2026-12-24-play-from-exile.md`, `ENGINE-2026-12-24-cast-while-resolving.md`. Carried: O-40, O-21, L2, O-52 (Mask), O-53 (D84), O-55 (Path of Ancestry), O-56 (named counters, "lose" keywords); asks `notes/engine-asks-batch5.md`, `notes/engine-asks-batch7.md`. For an engine slice: the checker fails Shattered Angel (`COMPILER-2026-12-24-8e6059a-review.md`). |
| Compiler | PR 24 `8e6059a` (merge `ab7955b`), C9a (`COMPILER-2026-12-24-8e6059a-review.md`) | engine 0.3.58, DSL 0.41; relay `compiler-decks-8e6059a/`, `compiler-card-status-8e6059a/` | none; next compiler slice after two more engine slices |
| Play | PR 18 `79f4944` (merge `d80aa72`), play 0.4.0, self-contained Windows zip (CI artifact `mtg-play-windows`), bug report, cards not working yet (`PLAY-2026-12-24-79f4944-review.md`); bot unchanged, **839/1000** | engine 0.3.52, decks `6932ea9` | none; findings F1–F6 of that review for the verify and re-pin slice |

## Next 3 slices <!-- budget 1900 -->
Rule: START §10.8. Engine slices are built, reviewed and merged by Duet.
1. **E10** (engine, Opus/Opus): 9 deck cards. Built, in review by Duet (PR 36, head `4f56a20`), not merged.
2. **Ward** (engine, Opus/Opus): plan checked. +1 deck card.
3. **Modes** (engine): plan checked, 4–6 cards.
Then, checked: **{X}** (4–8), **convoke** (3–4), **Auras** (3–4), **play from exile** (3–4), **casting while resolving** (3–4).
Compiler and Play trim their routine with their next slice (user, 2026-12-23).
R-12: tokens a slice, E9a/E9b against the next two; drop the map if no help.
Readings the user agreed to on 2026-12-23: archive.
After that: `notes/milestone-3-plan.md` "Regrouped 2026-12-23".

Reviewer IDs R-n; builders keep O-n in their `HANDOFF.md` (engine items worth knowing, reviewer notes (a)–(c): archive).
- R-3: Auras: plan checked, after convoke (engine O-10, O-1).
- R-4: closed 2026-12-12 (D71, engine 0.3.38).
- R-5: compiler verdicts checked against the engine: (a) done in compiler CI; (b) first piece done (engine CI checks the four decks); the rest waits for milestone 5.
- R-6 and other doc fixes, parked: folded into whichever batch next edits each file (`notes/parked-r6-r7-r8.md`).
- R-7: mana abilities during casting: {T}-only (0.3.34), untargeted (0.3.36), sacrifice-self (0.3.40) done; still open: other costs mid-payment, convoke/improvise (planned), delve, "spend as though" (`notes/parked-r6-r7-r8.md`).
- R-8 (parked): scenario files in card names (`notes/parked-r6-r7-r8.md`).
- R-9 (parked): prompts say what the choice does in plain words; rule after the card-text base (archive).
- R-11 (parked): no upper limit on card-file numbers; reopen before any feature loads card files from outside the compiler (archive).
Interpretations: engine `docs/cr/INTERPRETATIONS.md`. Tooling: `notes/reviewer-tooling.md`.

## Coverage <!-- budget 350 -->
Compiler `8e6059a`, engine pin 0.3.58: **Dain 66/79, Frodo 64/76, Slow Samurai 57/73, Vrondiss 53/77**. Corpus: all Commander-legal **4276/32502**, precon 154/652, own 218/280. Detail: archive.

## Slice log <!-- budget 400 -->
From 2026-12-23: one line per slice in `notes/slice-costs.md`. Before that:
- C7 batch 7 (compiler PR 18): Sonnet/Sonnet; 1+1+0; 2 planning/status (ruling, report+HANDOFF) vs 2 code.
- E6c (engine PR 28): Sonnet/Opus; 2+1+0; 4 planning/status vs 2 code. Usage %: user adds.

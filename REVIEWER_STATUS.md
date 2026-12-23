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

## Fast run until 2026-12-24 04:00 UTC <!-- budget 1900 -->
User, 2026-12-23 (Wednesday 9 PM the user's time). These win over START and the milestone plan until then; afterwards delete this section and the normal rules return (a slice still running continues; no new Opus slice here).
- The coordinator starts every thread on its ruling's model, next one as soon as a lane is free. Opus slices run here too (START §7.8 paused). Fresh thread per build, review and fix; 150k context cap; quiet tests; builders never merge.
- Three lanes, priority engine, Play, compiler. The next engine ruling doesn't wait for the compiler half; a compiler half follows each engine merge.
- **Engine pair:** two builders side by side on different areas (never both in layers, replacement or casting). The second leaves version, CHANGELOG, HANDOFF, DECISIONS ID, schema version, capabilities, contract and dist alone, notes what's left in commit messages, and opens its PR only after the first merges and it has merged `main` in. Messy merge: back to one engine slice at a time.
- With no pair running, the next engine builder branches from the open PR's head. A walkthrough is written while the previous slice builds; its review doesn't wait for the full test run.
- One final push per engine slice; safety pushes about hourly with `[skip ci]`.
- Review starts when the PR opens; merge only with approval and green CI on the head; don't poll. Reviews of different repos may overlap, but **one at a time does the last step** (merge, review file, relay, this file, next ruling): fetch, rebase, run `state_budget.py` first. Findings that don't block go into the next ruling.
- Each merged slice: one line in `notes/slice-costs.md`, in the review's commit.
- At the end, one message to the user: slices merged, deck lines before (46/50/37/48) and after, what is unfinished.

## Heads and open rulings <!-- budget 2400 -->
Last merges and every reviewer PR up to 64: archive. Standing process (branches, PRs, the review thread merges, one review per batch, no builds to the user's PC until asked, .NET 10): START §2–§3 and archive.

| Repo | Head reviewed (on main) | Pins | Open ruling |
|---|---|---|---|
| Engine | PR 28 `e66301f` E6c (checker and manifest gaps; 20 of 22 named cards now pass), 0.3.52, DSL v0.35, PlayerApi 1.9.0 (`ENGINE-2026-12-19-e6dc897-review.md`, Opus; F1 enter-return helper on cards with a static, F2 report lines) | relay `engine-contract-0.3.51/`+`0.3.52/`, `engine-checkcard-0.3.51/`+`0.3.52/`, `engine-player-0.3.52/` | `ENGINE-2026-12-23-e7a-triggers-abilities.md` (first) and `ENGINE-2026-12-23-e7b-chosen-type-counts.md` (second), a pair; then `ENGINE-2026-12-23-e8a-storied-statics.md` and `ENGINE-2026-12-23-e8b-library-payment-colour.md`, the next pair. Carried: O-40, O-21, L2, O-52 (Mask), O-53 (D84), O-54 (Forge Anew), O-55 (Path of Ancestry); asks `notes/engine-asks-batch5.md`, `notes/engine-asks-batch7.md`. |
| Compiler | PR 18 `054fcc0` (merge `9e91707`), C7 batch 7 (`COMPILER-2026-12-19-054fcc0-review.md`) | engine 0.3.51, DSL 0.35; relay `compiler-decks-6932ea9/`, `compiler-card-status-054fcc0/` | `COMPILER-2026-12-23-c8a-repin-0.3.52.md` |
| Play | PR 16 `ec03bd5`, play 0.2.3 (`PLAY-2026-12-17-11542ae-review.md`: judging seeds only on PR open; 784/1000 repeated exactly), bot-v1 1.1.0 | engine 0.3.41, decks `cfe9a2f` | `PLAY-2026-12-23-p6-repin-0.3.52.md`, building since 2026-12-23 01:49 UTC |

## Next 3 slices <!-- budget 1900 -->
Standing rule: START §10.8.
Milestone 3 go: 2026-12-17 20:28 UTC.
1. **E7a + E7b** (engine pair, Opus/Opus, no walkthrough): 10 cards (triggers and abilities; checker fixes F1, F3) and 9 cards (chosen type, counters, counted bonuses). E7a: PR 29 open. E7b: coded, waits for PR 29.
2. **P6** (Play, Sonnet/Sonnet): building.
3. **C8a** (compiler, Sonnet/Sonnet): re-pin 0.3.52, 5 deck cards, lords. Ready. Then C8b after E7a merges.
4. **E8a + E8b** (next engine pair, Opus/Opus, 9 cards each). E8a (storied, statics; no walkthrough) starts now from PR 29's head `f4da175`; PR after E7b merges. E8b (top of library, payment, colour choice): walkthrough now, code once it is approved and E7b's PR is open.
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
Compiler `054fcc0`, engine pin 0.3.51: **Dain 46/79, Frodo 50/76, Slow Samurai 37/73, Vrondiss 48/77**. Corpus: all Commander-legal **3765/32502**, precon 140/652, own 163/280. Detail: archive.

## Slice log <!-- budget 600 -->
From 2026-12-23: one line per slice in `notes/slice-costs.md`. Before that:
- C7 batch 7 (compiler PR 18): Sonnet/Sonnet; 1+1+0; 2 planning/status (ruling, report+HANDOFF) vs 2 code.
- E6c (engine PR 28): Sonnet/Opus; 2+1+0; 4 planning/status vs 2 code. Usage %: user adds.

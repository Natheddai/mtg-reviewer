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
| Engine | PR 44 `75b1094` (merge `263bffd`), other ways to pay, 0.3.67, **DSL v0.44 (open; v0.43 frozen, last in `0.3.65/`; pinning `0.3.66/` or `0.3.67/` freezes v0.44)**, PlayerApi 1.23.0 (`ENGINE-2026-12-24-c7c5fcb-review.md`). **Waiting for v0.44: 5 cards (Expertise, Buster Sword, Winds of Abandon, Kentaro, Prismatic Strands); no `72270b2` card changes verdict. O-28 fixed; the suggested payment now takes the least life** | relay `engine-contract-` and `engine-checkcard-` `0.3.52/`, `0.3.56/`, `0.3.58/`, `0.3.60/` to `0.3.67/`; `engine-player-` `0.3.52/`, `0.3.60/` to `0.3.67/` | `ENGINE-2026-12-24-left-over-cards.md` (order: "Next 3 slices"). Carried: O-40, O-21, L2, O-52 (Mask), O-53 (D84), O-56 (named counters, "lose" keywords), O-69 (slow big boards); asks `notes/engine-asks-batch5.md`, `notes/engine-asks-batch7.md` (new: destroy/exile target artifact or enchantment, 28 cards, Disenchant). |
| Compiler | PR 26 `72270b2` (merge `8834aa6`), C11 (`COMPILER-2026-12-24-72270b2-review.md`) | engine 0.3.65, DSL 0.43; relay `compiler-decks-72270b2/` (needs engine 0.3.65+), `compiler-card-status-72270b2/` | `COMPILER-2026-12-24-c12-v044.md` (pin 0.3.67, 5 deck cards, memory limit trial) |
| Play | PR 20 `261292d` (merge `dc7f4d7`), play 0.5.0, the early Windows build (`PLAY-2026-12-24-261292d-review.md`); bot-v1 1.3.0, **no win rate yet** (finish line stopped by O-28) | engine 0.3.60, decks `7a002ab` | none. After the Annex fix is in relay/: re-pin and a full finish line on fresh seeds |

## Next 3 slices <!-- budget 1900 -->
**Duet's engine order (user, 12-24);** Duet builds, reviews, merges. Left-over cards 1 merged. Next (Opus/Opus), plans in `ENGINE-2026-12-24-left-over-cards.md`:
1. **Left-over cards 2** (3 deck lines): first the Kentaro {X} fault and names for triggers and replacements being ordered (user, 12-24); Klauth, Crucible of the Spirit Dragon, Konda's Banner.
2. **Left-over cards 3** (3 lines): Depala, Banner of Kinship, Mystic Forge.
3. **Token copies** (3; Helm of the Host, Cadric): `ENGINE-2026-12-24-token-copies.md`.
Then the **small separate shapes** of the casting ruling. Not in the order: Banishing Slash, Underdark Rift, Mosswort Bridge. Coordinator's suggestion (**user has not approved**): add them to the left-over cards, step c.
Play (O-28): re-pin to `engine-player-0.3.67/`, full finish line on fresh seeds, before the 275-card build.
Play: trim routine next slice.
R-12 closed (user, 12-24): map stays, no comparison.
After that: `notes/milestone-3-plan.md` "Regrouped 2026-12-23".

Reviewer IDs R-n; builders O-n in `HANDOFF.md`. Closed and older: archive.
- R-5: engine checks compiler verdicts: (a) done; (b) four decks done, rest at milestone 5.
- R-6, doc fixes (parked): with the next edit of each file (`notes/parked-r6-r7-r8.md`).
- R-7: mana abilities during casting: {T}-only (0.3.34), untargeted (0.3.36), sacrifice-self (0.3.40), convoke and improvise (0.3.63) done; still open: other costs mid-payment, delve, "spend as though" (`notes/parked-r6-r7-r8.md`).
- R-8 (parked): scenario files in card names (`notes/parked-r6-r7-r8.md`).
- R-9 (parked): prompts say what the choice does in plain words; after the card-text base.
- R-11 (parked): no upper limit on card-file numbers; reopen before loading card files not from the compiler.
CR readings: engine `docs/cr/INTERPRETATIONS.md`. Tooling: `notes/reviewer-tooling.md`.

## Coverage <!-- budget 350 -->
Compiler `72270b2`, engine pin 0.3.65: **Dain 70/79, Frodo 70/76, Slow Samurai 61/73, Vrondiss 66/77**. Corpus: all Commander-legal **4383/32502**, precon 163/652, own 245/280. Detail: archive.

## Slice log <!-- budget 400 -->
From 2026-12-23: one line per slice in `notes/slice-costs.md`. Before that:
- C7 batch 7 (compiler PR 18): Sonnet/Sonnet; 1+1+0; 2 planning/status (ruling, report+HANDOFF) vs 2 code.
- E6c (engine PR 28): Sonnet/Opus; 2+1+0; 4 planning/status vs 2 code. Usage %: user adds.

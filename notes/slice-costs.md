# Slice costs (user, 2026-12-23)
One line per merged slice, written in the same commit as its review. The user supplies the usage readings; add each with its time.
**Run "2x":** slices from 2026-12-23 count at half usage (until January 3, per the user), so compare them with earlier weeks only after doubling.

## Housework, before and after (milestone 4)

**Reading before work starts**, KB of the files a new thread is told to read (main before → slice 1):

| thread | before | after | of before |
|---|---:|---:|---:|
| coordinator | 22.9 | 7.2 | 31% |
| reviewer | 40.0 | 16.4 | 41% |
| engine builder | 18.2 | 8.1 | 45% |
| compiler builder | 18.7 | 7.4 | 40% |
| play builder | 14.2 | 6.6 | 46% |

The ruling comes on top: engine rulings were 10-16 KB, compiler 2-5, play 3-4; from now 5 KB at most.

**Test times before** (GitHub CI, recent PR runs, wall clock): engine `ci` 19-42 min (suite job 18-41, surface job 4-8, game jobs 4-6); compiler `ci` 26-36 min (pytest on 3.10 and 3.13 20-36 each, corpus line 12-22); play `ci` 11-21 min (`rest` part 13-18), `verify-windows` 15-16.
On the commits before slice 1 (`2ad30d9`/`d6f9070`, `298f6de`/`8331929`, `32d2281`/`31bb105`): engine 28, compiler 28-37, play 14-21 min.

**Test times after** (slice 2, pull-request runs at `25d3f09`/`4c2cb79`, `b4614e9`/`25253af`, `32a6946`): engine `ci` 18-22 min (suite 17-21, surface 3-5, game jobs 2-3); compiler `ci` 18-22 min (test jobs 15-22, corpus line 17); play `ci` 11 min (`rest` 5-9, `games` 4-8). `verify-windows` unchanged.

**Cost per slice before:** usually 1 build and 1 review session. Dollar figures on record: compiler builds $5 and $8; engine builds $25 and up ($26-35 lately), a fix $6, a review about $15. Older sessions' costs can't be read now. After: open until three slices per builder (engine, compiler, play) have merged after the housework (user, 2026-12-28), then compare. Engine PR 64 is the first.

| slice | PR | build model/review model | sessions build+review+fix | start-merge time (UTC) | deck cards gained | usage % if known |
|---|---|---|---|---|---|---|
| E7a (2x) | engine 29 | Opus/Opus | 1+1+0 | 2026-12-23 02:06 – 03:33 | 0 yet; 10 cards ready, counted when C8b lands | |
| C8a (2x) | compiler 19 | Sonnet/Sonnet | 1+1+0 | 2026-12-23 02:06 – 06:57 | 5 (Dain +2, Frodo +3) | |
| E7b (2x, 300k) | engine 30 | Opus/Opus | 2+1+0 | 2026-12-23 02:06 – 08:00 | 0 yet; 9 cards ready, counted when C8c lands | |
| P6 (2x) | play 17 | Sonnet/Sonnet | 2+2+1 | 2026-12-23 01:49 – 09:33 | 0 (decks `6932ea9`; bot 839/1000) | |
| C8b (2x) | compiler 20 | Sonnet/Sonnet | 1+1+0 | 2026-12-23 06:58 – 09:55 | 12 (Dain +2, Frodo +4, Samurai +5, Vrondiss +1) | |
| C8c (2x) | compiler 21 | Sonnet/Sonnet | 5+2+0 (build in parts) | 2026-12-23 09:58 – 13:55 | 8 (Dain +2, Frodo +2, Samurai +4, Vrondiss +2) | |
| E8a (2x, 300k) | engine 31 | Opus/Opus | several (count not in its report)+6+1 (fix: CI time limit) | 2026-12-23 02:06 – 14:39 | 0 yet; 9 cards ready, counted when C8d lands | |
| E8b (2x, 300k) | engine 32 | Opus/Opus | several (count not in its report)+5+0 | 2026-12-23 02:49 – 16:54 | 0 yet; 9 cards ready, counted when C8e lands | |
| C8d (2x) | compiler 22 | Sonnet/Sonnet | 11+3+3 | 2026-12-23 14:42 – 18:28 | 9 (Dain +7, Frodo +1, Vrondiss +1) | |
| C8e (2x) | compiler 23 | Sonnet/Sonnet | 4+1+0 | 2026-12-23 18:30 – 23:40 | 10 (Dain +2, Frodo +2, Samurai +5, Vrondiss +1) | |
| E9a (2x, 300k) | engine 33 | Opus/Opus | 6+6+0, plus 1 ruling, 1 walkthrough, 1 walkthrough review | 2026-12-23 16:55 – 23:42 | 0 yet; 7 cards ready, counted when C9 lands | |
| E9b (2x, 300k) | engine 34 | Opus/Opus | several (count not in its report)+1+0, plus 1 ruling, 1 walkthrough review | 2026-12-23 16:57 – 12-24 00:21 | 0 yet; 6 cards ready, counted when C9a lands | |
| Code map (2x) | engine 35 | Sonnet/Sonnet | 1+1+0 | 2026-12-24 00:21 – 02:41 (paused at the usage limit) | 0 (no cards) | |
| C9a (2x) | compiler 24 | Sonnet/Sonnet | 1+1+0, plus 1 ruling | 2026-12-24 00:21 – 07:43 (review paused at the usage limit) | 13 (Dain +5, Frodo +2, Samurai +6); includes the E9a and E9b cards; sessions: 1 build, 1 review; mistakes found: 1 doc wording in review (plus 1 engine checker fault, not this slice's), 0 after merge so far | |
| Play 0.4.0 (2x) | play 18 | Sonnet/Sonnet | 1+1+0 | 2026-12-24 03:02 (first commit) – 07:45 | 0 (no cards); sessions: 1 build, 1 review; mistakes found: 0 blocking and 2 minor in review (F4, F5), 0 after merge so far | |
| E10 (2x) | engine 36 | Opus/Opus | 1+1+0, plus 1 ruling, 1 review stopped before merging | 2026-12-24 03:06 (first commit) – 09:08 | 0 yet; 9 cards ready, counted when the next compiler slice lands; mistakes found: 0 blocking, 2 rules and 1 unreported skipped test in review, 0 after merge so far | |
| Ward (2x) | engine 37 | Opus/Opus | 1+1+0, plus 1 ruling, 1 walkthrough, 1 plan check | 2026-12-24 09:12 – 10:23 | 0 yet; 1 card ready (Samurai), counted when the next compiler slice lands; three cards already counted now follow the rules; mistakes found: 0 in play, 2 untested cases in review, 0 after merge so far | |
| Play 0.4.1 (2x) | play 19 | Sonnet/Sonnet | 1+1+0 | 2026-12-24 08:33 (first commit) – 11:48 | 0 (no cards); sessions: 1 build, 1 review; mistakes found: 0 blocking; 3 display or script faults and 3 minor in review (R1–R6), 0 after merge so far | |
| Modes (2x) | engine 38 | Opus/Opus | 1+1+0 (the builder's session also moved it to DSL v0.43 before review), plus 1 ruling, 1 walkthrough, 1 plan check | 2026-12-24 10:26 – 12:14 | 0 yet; 4 cards ready (Frodo 2, Vrondiss 2), counted when a compiler slice on DSL v0.43 lands; mistakes found: 0 in supported cards, 1 small fault and 1 untested case in review, 0 after merge so far | |
| C10 (2x) | compiler 25 | Sonnet/Sonnet | 1+1+0 (one small fix by the builder during review), plus 1 ruling | 2026-12-24 11:55 (first commit) – 13:13 | 14 (Dain +3, Frodo +1, Samurai +2, Vrondiss +4); sessions: 1 build, 1 review; mistakes found: 3 card checks that could not fail and 1 minor in review, 0 after merge so far | |
| {X} (2x) | engine 39 | Opus/Opus | 1+1+0, plus 1 ruling, 1 walkthrough, 1 plan check | 2026-12-24 12:16 – 13:59 | 0 yet; 4 cards ready (Vrondiss 4), counted when a compiler slice on DSL v0.43 lands; mistakes found: 0 in supported cards, 2 wrong texts, 1 wrong sentence in the player guide, 1 undeclared limit and 4 untested pieces in review, 0 after merge so far | |
| Convoke (2x) | engine 40 | Opus/Opus | 1+1+0, plus 1 ruling, 1 walkthrough, 1 plan check | 2026-12-24 14:03 – 15:16 | 0 yet; 3 cards ready (Samurai 2, Vrondiss 1), counted when a compiler slice on DSL v0.43 lands; Banner of Kinship left; mistakes found: 0 in supported cards, 1 wrong list, 1 old fault it leaves open and 1 loose test in review, 0 after merge so far | |
| Auras (2x) | engine 41 | Opus/Opus | 1+1+0, plus 1 ruling, 1 walkthrough, 1 plan check | 2026-12-24 15:19 – 16:29 | 0 yet; 3 cards ready (Frodo 3), counted when a compiler slice on DSL v0.43 lands; Konda's Banner left; mistakes found: 0 in the new cards, 1 random-game floor that holds by luck and 1 old fault in a supported card (Masterwork of Ingenuity, not this slice's) in review, 0 after merge so far | |
| Play from exile (2x) | engine 42 | Opus/Opus | 1+1+0, plus 1 ruling, 1 walkthrough, 1 plan check | 2026-12-24 16:32 – 17:34 | 0 yet; 3 cards ready (Dain 1, Vrondiss 2), counted when a compiler slice on DSL v0.43 lands; Mystic Forge left; Masterwork of Ingenuity (Dain, counted already) now works; mistakes found: 0 in the new cards, 1 old fault in supported cards (Torbran and protection with a source that has left, not this slice's) in review, 0 after merge so far | |
| Casting while resolving, Annex fix (2x) | engine 43 | Opus/Opus | 1+1+0, plus 1 ruling, 1 walkthrough, 1 plan check | 2026-12-24 17:37 – 19:17 | 0 yet; 2 cards ready (Rishkar's Expertise, Buster Sword: Frodo 1, Samurai 1, Vrondiss 1), counted when a compiler slice on DSL v0.44 lands; Mosswort Bridge left; the Norn's Annex crash (Play O-28) and the colour of a source that has left are fixed; mistakes found: 0 in the new cards, 1 old fault in a supported card (Norn's Annex: the suggested payment wastes life, not this slice's) in review, 0 after merge so far | |
| Play 0.5.0 (2x) | play 20 | Sonnet/Sonnet | 1+1+0 (three small fixes by the builder during review) | 2026-12-24 12:17 (first commit) – 19:53 | 0 (no cards); sessions: 1 build, 1 review; mistakes found: 1 page or script fault in review (two tries) and 1 report line, 0 after merge so far | |
| C11 (2x) | compiler 26 | Sonnet/Sonnet | 1+1+0 (small fixes by the builder during review), plus 1 ruling | 2026-12-24 19:32 (first commit) – 20:43 | 17 (Dain +1, Frodo +5, Samurai +2, Vrondiss +9); sessions: 1 build, 1 review; mistakes found: 1 misread wording (no card today), 1 card check that could not fail, 3 missing checks and 1 report line in review, 0 after merge so far | |
| Left-over cards 1 (2x) | engine 44 | Opus/Opus | 1+1+1 (fix: one line and its test) | 2026-12-24 19:22 – 21:15 | 0 yet; 3 cards ready (Winds of Abandon, Kentaro, Prismatic Strands: Frodo 2, Samurai 2), counted when a compiler slice on DSL v0.44 lands; Konda's Banner and Banner of Kinship left; Norn's Annex: the suggested payment takes the least life; mistakes found: 1 blocking in review (four supported cards refused, none in the decks; CI was green), 1 fault no printed card has, 0 after merge so far | |
| Left-over cards 2 (2x) | engine 45 | Opus/Opus | 1+1+0 | 2026-12-24 21:17 – 22:40 | 0 yet; 2 cards ready (Klauth, Crucible of the Spirit Dragon: Vrondiss 2), counted when a compiler slice on DSL v0.44 lands; names in the ordering questions (user's request); Konda's Banner left; mistakes found: 2 wrong or vague labels in review (Path of Ancestry, Duergar Hedge-Mage; words only), 0 after merge so far | |
| Left-over cards 3 (2x) | engine 46 | Opus/Opus | 1+1+0 | 2026-12-24 22:42 – 23:58 | 0 yet; 3 cards ready (Depala, Konda's Banner, Banner of Kinship: Dain 1, Samurai 2), counted when a compiler slice on DSL v0.45 lands; Mystic Forge left; two ordering labels and 99 card texts better; mistakes found: 0 in review (the builder caught that v0.44 was about to be frozen and moved its additions to v0.45), 0 after merge so far | |
| C12 (2x) | compiler 27 | Sonnet/Sonnet | 1+1+1 (fix: 14 test values), plus 1 ruling | 2026-12-24 21:33 (first commit) – 2026-12-25 00:28 | 7 (Frodo +3, Samurai +3, Vrondiss +1); sessions: 1 build, 1 review; mistakes found: 14 tests red on the first head (stale version values) and 2 card checks that miss one detail, 0 after merge so far | |
| C13 (2x) | compiler 28 | Sonnet/Sonnet | 1+1+0, plus 1 ruling | 2026-12-25 00:29 (build session start) – 02:22 | 5 (Dain +1, Samurai +2, Vrondiss +2); sessions: 1 build, 1 review; mistakes found: 3 failing tests fixed by the builder before push, 2 card checks that miss one detail in review, 0 after merge so far | |
| Token copies (2x) | engine 47 | Opus/Opus | 1+1+1 (fix: one line of a test) | 2026-12-24 23:59 – 2026-12-25 01:45 | 0 yet; 2 cards ready (Helm of the Host, Cadric: Dain 2, Frodo 1), counted when a compiler slice on DSL v0.45 lands; sessions: 1 build, 1 review, 1 fix; mistakes found: 1 blocking in CI (the random games no longer reached one old situation; no rule was wrong), 0 after merge so far | |
| Small cards A (2x) | engine 48 | Opus/Opus | 1+1+0 | 2026-12-25 01:47 – 03:17 | 0 yet; 3 cards ready (Dáin Ironfoot, Dwarven Vigilantes, Glóin: Dain 3), counted when a compiler slice on DSL v0.46 lands; sessions: 1 build, 1 review; mistakes found: 0 in review, 0 after merge so far | |
| Small cards B (2x) | engine 49 | Opus/Opus | 1+1+0 | 2026-12-25 03:20 – 04:55 | 0 yet; 3 cards ready (Taurean Mauler, Rhythm of the Wild, Sensei Golden-Tail: Vrondiss 2, Samurai 1), counted when a compiler slice on DSL v0.46 lands; Druid of Purification left, now in the slice of the two planeswalkers; sessions: 1 build, 1 review; mistakes found: 0 in review, 0 after merge so far | |
| Play 0.6.0 (2x) | play 21 | Sonnet/Sonnet | 1+1+0 (fixes by the builder during review) | 2026-12-24 21:43 (PR opened) – 2026-12-25 01:39 | 0 (re-pin); sessions: 1 build, 1 review; mistakes found: 1 stuck page choice and 1 withdrawn engine pin in review, 0 after merge so far | |
| Planeswalkers, the rule (2x) | engine 50 | Opus/Opus | 1+1+0 | 2026-12-25 04:57 – 06:25 | 0 (as planned; the two planeswalkers, Banishing Slash and Druid of Purification come next); sessions: 1 build, 1 review; mistakes found: 0 in play in review (about 1% of avoidable time, first step of the next slice), 0 after merge so far | |
| Planeswalker cards (2x) | engine 51 | Opus/Opus | 1+1+0 | 2026-12-25 06:26 – 08:30 | 0 yet; 4 cards ready (The Wandering Emperor, The Eternal Wanderer, Banishing Slash: Samurai 3; Druid of Purification: Vrondiss 1), counted when a compiler slice on DSL v0.46 lands; sessions: 1 build, 1 review; mistakes found: 1 in review (only when a player concedes mid-choice; next slice), 0 after merge so far | |
| Classes, dice, Underdark Rift (2x) | engine 52 | Opus/Opus | 1+1+0 | 2026-12-25 08:30 – 10:00 | 0 yet; 2 cards ready (Barbarian Class, Underdark Rift: Vrondiss 2), counted when a compiler slice on DSL v0.46 lands; Summon: Yojimbo left out for size, now a slice of its own; sessions: 1 build, 1 review; mistakes found: 0 in play in review (one wrong sentence for Play), 0 after merge so far | |
| Hidden cards (2x) | engine 53 | Opus/Opus | 1+1+0 | 2026-12-25 10:01 – 11:23 | 0 yet; 2 cards ready (Mystic Forge: Frodo 1, Mosswort Bridge: Vrondiss 1), counted when a compiler slice on DSL v0.46 lands; sessions: 1 build, 1 review; mistakes found: 0 of this slice in review (1 older one, since 0.3.49: a card that a leaving player controls but doesn't own stays in play; next slice), 0 after merge so far | |
| Monarch, sneak (2x) | engine 54 | Opus/Opus | 1+1+1 | 2026-12-25 18:49 – 21:25 | 0 yet; 2 cards ready (Crown of Gondor, Leonardo: Samurai 2), counted when a compiler slice on DSL v0.47 lands; sessions: 1 build ($24.90), 1 fix ($5.82), 1 review (about $15, the slow-boards plan and its trial included); mistakes found: 0 in play in review; 2 stopped the merge (card format number, a test that left a setting wrong), 0 after merge so far | |
| Slow big boards, Mask of Memory (2x) | engine 55 | Opus/Opus | 1+1+1 | 2026-12-25 23:58 (first commit) – 2026-12-26 01:24 | 0 (no new deck card; games on big boards end); sessions: 1 build, 1 fix, 1 review (the slice 10 ruling included); mistakes found: 0 in play in review (1 untested guard, next slice); 1 stopped the merge (seven tests with the old version number), 0 after merge so far | |
| C14a (2x) | compiler 29 | Sonnet/Sonnet | 1+1+0, plus 1 ruling (shared with C14b) | 2026-12-25 19:04 (first commit) – 22:42 | 9 (Dain +5, Frodo +1, Samurai +1, Vrondiss +2); sessions: 1 build, 1 review; mistakes found: 8 failing tests fixed by the builder before push, 1 card check that misses one detail in review, 0 after merge so far | |

**Engine 64 against earlier engine builds** (session records, list-price estimates; steps are turns):

| Session | Cost | Tokens | Steps | A step | Tokens a step |
|---|---|---|---|---|---|
| Engine 64 build, Sonnet | $2.11 | 6.9M | 73 | $0.029 | 95k |
| Engine 64 review, Sonnet (partial record) | about $2 | about 7M | about 45 | about $0.05 | about 150k |
| Fix, engine 60, Opus | $4.18 | 5.5M | 71 | $0.059 | 78k |
| Two larger Opus builds (sessions of 2026-12-26) | $20.56, $22.04 | 22M, 19M | 188, 243 | $0.11, $0.09 | 117k, 78k |

Reading before work: builder 10.9 KB of repo files. First model request: 119k tokens, against 103-104k in the Opus fix and one Opus build, so the shorter files have not shown up as a smaller start. It cannot show that the housework saved money: one small slice, another model, and no earlier Sonnet engine build. The cheaper step mostly reflects the model's price.

## Memory limit trial (user, 2026-12-24)
CLAUDE_CODE_AUTO_COMPACT_WINDOW=250000 (was 500000) is tried on C13 (moved from C12, which ran with the old value), in a new thread; check there that it is active. Compare with C11's build session ("Add 17 waiting deck cards"):

| figure | C11 build |
|---|---|
| tokens read | 36.9M (plus 0.6M written to cache) |
| model steps | 172 |
| cost | $7.97 ($0.046 a step) |
| times it summarized itself | 1 (at 379k, down to 98k) |
| files read before that and read again after | 30 |
| mistakes found in review | 1 misread wording, 1 check that could not fail, 3 missing checks, 1 report line |

For scale, review found 1 wording mistake in C9a and 4 in C10. **Keep only if** cost per step falls, total cost does not rise and review finds no more mistakes than usual; otherwise tell the user to remove the variable. One slice is weak evidence: check again after three.
Measure with `list_events` on the build session (the last result event has the totals).

**Result on C13 (build session "Add five more deck cards", 250000 active):**

| | C11 (500000, 17 cards) | C13 (250000, 5 cards) |
|---|---|---|
| tokens read | 36.9M (+0.6M cache write) | 17.1M (+0.5M) |
| model steps | 172 | 128 |
| cost | $7.97 ($0.046 a step) | $4.97 ($0.039 a step) |
| times it summarized itself | 1 (at 379k) | 3 (at about 180k, to about 75-83k) |
| files read again after a summary | 30 | about 40 (counts file names in read and shell calls, so it overcounts; C11's method is not recorded) |
| mistakes found in review | 1 wording, 1 + 3 checks, 1 report line | 0 wording, 2 checks |
| Play 0.7.0, test build (2x) | play 22 | Sonnet/Sonnet | 1+1+0 (fixes by the builder during review) | 2026-12-25 02:52 (PR opened) – 10:36 | 0 (re-pin; 279 of 305 deck lines in the build); sessions: 1 build, 1 review; mistakes found: 1 check-script fault and 3 suite failures before merge, 0 after merge so far | |
| Play CI under 40 min, O-30 (2x) | play 23 | Sonnet/Sonnet | 1+1+0 | 2026-12-25 21:52 (PR opened) – 2026-12-26 01:07 | 0 (CI half of the sixteen-cards slice); sessions: 1 build, 1 review; mistakes found: 1 weakened upload gate in review (carried to 0.8.0), 0 after merge so far | |

Tokens, steps and cost are measured (session totals); steps and summaries are counted from the whole transcript. **Keep:** cost per step fell 16%, total cost did not rise, and review found no more mistakes. Weak: five cards against 17, so only cost per step compares; per card C13 cost $0.99 against $0.47, which fixed per-slice work could explain. Check again after three slices.

## Usage readings (2x)
- 2026-12-23 01:57 UTC: weekly 2%, 5-hour 8%.
- 2026-12-23 06:02 UTC: weekly 18%, 5-hour 100%.
- 2026-12-23 22:05 UTC: weekly 66%, 5-hour 27%.
- 2026-12-23 23:02 UTC: weekly 72%, 5-hour 62%.
| C14b (2x) | compiler 30 | Sonnet/Sonnet | 1+1+0 (one test fix by the builder during review) | 2026-12-26 00:05 (PR opened) – 2026-12-26 01:26 | 8 (Frodo +1, Samurai +3, Vrondiss +4; 296 of 305); sessions: 1 build, 1 review; mistakes found: 1 stale test failing CI before merge, 0 after merge so far | |
| Stack copies (2x) | engine 56 | Opus/Opus | 1+1+0 | 2026-12-26 01:26 – 04:43 (about 1 h 35 of it waiting for a usage limit) | 0 yet; 2 cards ready (Strionic Resonator: Frodo 1, Wyll's Reversal: Vrondiss 1), counted when a compiler slice on DSL v0.48 lands; sessions: 1 build, 1 review (the ruling for slice 10b included); mistakes found: 0 in review, 0 after merge so far | |
| P8 (2x) | play 24 | Sonnet/Sonnet | 1+1+0 (test and check fixes by the builder during review) | 2026-12-26 01:38 (PR opened) – 2026-12-26 04:44 | 0 (decks `1797c9d`, 296 of 305); sessions: 1 build, 1 review; mistakes found: 4 stale tests and 1 racing check failing CI before merge, 0 after merge so far | |
| C15 (2x) | compiler 31 | Sonnet/Sonnet | 1+1+0 (one test fix by the builder during review) | 2026-12-26 01:30 – 05:32 (part of it waiting for a usage limit) | 2 (Samurai +2: Crown of Gondor, Leonardo; 298 of 305); sessions: 1 build, 1 review (the C16 and next Play rulings included); mistakes found: 1 test failing CI before merge, 0 after merge so far | |
| Chaos Dragon and wording (2x) | engine 57 | Opus/Opus | 1+1+0 | 2026-12-26 (code commit 05:25) – 06:29 | 0 yet; 1 card ready (Chaos Dragon: Vrondiss 1), counted when C17 lands; 40 texts corrected; sessions: 1 build, 1 review (the rulings for slice 12 and C17 included); mistakes found: 0 in review (1 missing test, moved to slice 11), 0 after merge so far | |
| C16 (2x) | compiler 32 | Sonnet/Sonnet | 1+1+0 | 2026-12-26 06:50 (PR opened) – 07:13 | 2 (Frodo +1: Strionic Resonator; Vrondiss +1: Wyll's Reversal; 300 of 305); sessions: 1 build, 1 review; mistakes found: 0 in review, 0 after merge so far | |
| Sagas, Yojimbo (2x) | engine 58 | Opus/Opus | 1+1+0 | 2026-12-26 06:30 – 08:20 | 0 yet; 1 card ready (Summon: Yojimbo: Samurai 1), counted when C18 lands; sessions: 1 build, 1 review (the C18 ruling included); mistakes found: 0 in review, 0 after merge so far | |
| Prepared, Lorehold Archivist (2x) | engine 59 | Opus/Opus | 1+1+0 | 2026-12-26 08:20 (ruling ready) – 11:32 | 0 yet; 1 card ready (Lorehold Archivist: Dain 1), counted when C18 lands; sessions: 1 build, 1 review; mistakes found: 0 in review (1 older engine bug found and fixed by the builder), 0 after merge so far | |
| C17 (2x) | compiler 33 | Sonnet/Sonnet | 1+1+1 (a doc size limit, fixed by a second builder during review) | 2026-12-26 10:41 (PR opened) – 11:40 | 1 (Vrondiss +1: Chaos Dragon; 301 of 305); sessions: 1 build, 1 review (the last Play ruling included), 1 fix; mistakes found: 1 failing doc check before merge, 0 after merge so far | |
| Play 0.9.0 (2x) | play 25 | Sonnet/Sonnet | 1+1+0 | 2026-12-26 10:38 (PR opened) – 12:20 | 0 cards (re-pin: 300 of 305 in a build); sessions: 1 build, 1 review; mistakes found: 0 in review (1 gap in the checks, 0.8.0 not tried as an old version, moved to the last Play slice), 0 after merge so far | |
| Play 0.10.0 | play 26 | Sonnet/Sonnet | 1+1+1 | 2026-12-26 (PR opened to merge) | 0 cards (303 of 305 in a build); sessions: 1 build, 1 review; mistakes found: 1 in review (a discarded tab still lost the game), 0 after merge so far | |
| Klauth's Will freeze (2x) | engine 60 | Opus/Opus | 1+1+0 | 2026-12-26 11:44 – 12:44 | 0 (a freeze in play, and a checker fault: Battle-Mad Ronin can be supported at the next re-pin); sessions: 1 build, 1 review; mistakes found: 0 in review, 0 after merge so far | |
| C18 (2x) | compiler 34 | Sonnet/Sonnet | 1+1+0 | 2026-12-26 13:21 (review start) – 14:00 | 2 (Dain +1: Lorehold Archivist; Samurai +1: Summon: Yojimbo; 303 of 305); sessions: 1 build, 1 review; mistakes found: 3 small ones in review, none blocking, 0 after merge so far | |
| CI warnings (2x) | engine 61, compiler 35, play 27, reviewer 178 | Sonnet/Sonnet | 1+1+0 | 2026-12-26 (PRs opened) – 18:30 | 0 (no cards); sessions: 1 build, 1 review; mistakes found: 0 in review, 0 after merge so far | |
| Housework slice 1, documents (2x) | reviewer 180, engine 62, compiler 36, play 28 | Sonnet/Sonnet | 1+1+0 | 2026-12-27 (PRs opened about 03:08) – 03:48 | 0 (no cards); sessions: 1 build, 1 review (the slice 2 ruling included); mistakes found: 5 small losses of rule text in review, restored, 0 after merge so far | |
| Housework slice 2, faster tests (2x) | engine 63, compiler 37, play 29 | Sonnet/Sonnet | 1+1+0 | 2026-12-27 (PRs opened about 06:40) – 08:20 | 0 (no cards); sessions: 1 build, 1 review; mistakes found: 0 in the code, comparison-page figures to correct; 0 after merge so far | |
| Small test slice: empty search (2x) | engine 64 | Sonnet/Sonnet | 1+1+0, no ruling | 2026-12-27 09:50 (first commit) – 10:45 | 0 (no cards); mistakes found: 0 in the code, 1 doubled changelog prefix in review, 0 after merge so far | |
| Restricted mana offered (2x) | engine 66 | Sonnet/Sonnet | 1+1+0 | 2026-12-28 19:24 (first commit) – 2026-12-31 06:02 (waited for review) | 0 (no cards); mistakes found: 0 in the code, 1 stale contract copy caught by CI and fixed before review, 0 after merge so far | |
| Identical tokens, ruling and walkthrough (2x) | reviewer 196 and the review's | Opus/Opus | 1+1+0, documents only | 2026-12-31 06:18 – 07:00 | 0; mistakes found: 7 gaps in review, fixed in the documents; about $10 to write, review not counted yet | |
| Numbers never flip (2x) | engine 67 | Opus/Opus | 1+1+0 | 2026-12-31 06:27 (first commit) – 07:11 | 0 (no cards); mistakes found: 0 in the code, 1 older bug (O-87), 0 after merge so far | |
| Fixes before friends (2x) | play 32 | Sonnet/Sonnet | 1+1+0 | 2026-12-31 08:13 (first commit) – 10:15 | 0 (no cards); mistakes found: 0 in the code, auto-pass finding not reproduced, 0 after merge so far | |
| More cards: ranking, ten cards, schema review and three rulings (2x) | reviewer 203 and this one | Opus | 1 session, documents only | 2026-12-31 20:56 – 21:20 | 0; ten flagged cards read, all right; mistakes found: 0 | at least $9.65 (the session's own estimate; it was interrupted once) |
| Player-facing facts (2x) | engine 68 | Opus/Opus | 1+1+0 | 2026-12-31 20:27 (build started) – 21:34 | 0 (no cards); mistakes found: 0 that change a game, 8 small text faults in review (2 of them older), carried to the next slice, 0 after merge so far | about $21: build $16.04, review about $5 (estimates) |
| Groundwork for more cards (2x) | compiler 39 | Opus/Opus (the ruling says Sonnet; Duet's threads run on Opus) | 1+1+0 | 2026-12-31 21:19 (build started) – 22:29 | 0; corpus +1 (Battle-Mad Ronin, 4528); mistakes found: 0 in review, 0 after merge so far | at least $12.45: build at least $7.45 (interrupted once), review about $5 (estimates) |
| Screen A (2x) | play 33 | Sonnet/Sonnet | 1+1+0 (one small fix round in the builder session) | 2026-12-31, merged about 23:05 | 0 (no cards); mistakes found: 1 (cards showed name and cost as rules text) and 2 failing page-source tests, both fixed before merge; 4 notes carried; 0 after merge so far | not measured |
| Identical tokens as one group, R-13, eight text fixes (2x) | engine 69 | Opus/Opus | 1+1+0 | 2026-12-31 21:36 (build started) – 23:06 | 0 (no cards); mistakes found: 0 that change a game, 2 small ones in review (a false alarm in its own check, a fact missing from the key that nothing reads), 0 after merge so far; the review also found the cause of O-87 and tried its fix | about $29: build $20.64, review about $8 (estimates); planning about $10 besides (the row above) |
| Fixes: newest engine, findings, search messages, replay (2x) | play 34 | Sonnet/Sonnet | 1+1+0 | 2026-12-31 23:01 (build started) – 2027-01-01 00:05 | 0 (no cards); mistakes found: 1 old one fixed by the slice (bot counted a double-strike commander once), 0 in review, 0 after merge so far | not measured |
| Screen facts (mana on the board, spells that hit everything), O-87 (2x) | engine 70 | Opus/Opus (the ruling says Sonnet; O-87 asks Opus) | 1+1+0 | 2026-12-31 23:10 (build started) – 2027-01-01 00:23 | 0 (no cards); mistakes found: 0 that change a game, 3 small ones in review (a colour can read too high, a power-only minus told as a hit, a mana ability that gains life), 1 older one found by the builder (O-88), 0 after merge so far; the review also wrote the loop ruling and walkthrough | about $25: build $15.57, review about $9 (estimates) |
| Screen B: token piles, attack by number, hand sorting, Skip (2x) | play 35 | Sonnet/Sonnet | 1+1+0 | build pushed 2027-01-01 00:36, merged 01:01 | 0 (no cards); mistakes found: 1 old random-agent one the new seeds showed (fixed before merge), 0 others in review, 0 after merge so far | not measured |
| Known triggers, costs and effects joined (2x) | compiler 40 | Opus/Opus (the ruling says Sonnet; Duet's threads run on Opus) | 1+1+1 | 2026-12-31 22:31 (build started) – 2027-01-01 01:34 | corpus +484 (5012); mistakes found: 1 in review (21 cards whose ability the engine never offers, left out before the merge; the cause is in the engine, 0.3.88 and before), 4 notes carried, 0 after merge so far; 50 random cards read, all compiled right | about $24: build at least $10.15, review about $10 with the second look, fix $4.04 (estimates) |
| Repeat a loop N times, targets by power/toughness/mana value (2x) | engine 71 | Opus/Opus | 1+1+0 | 2027-01-01 00:29 (build started) – 01:47 | 0 by itself; 21 (with two artifacts 23) at the compiler's next re-pin; mistakes found: 0 that change a game, 3 small ones in review (two or fewer rounds refused, chance that starts in a later round, one test missing), 0 after merge so far; the review also found why 1,000 Treasures are slow and tried the repair, and wrote the next ruling | about $24: build $14.35, review about $10 (estimates) |
| Screen C: land piles, mana shown, In effect now (2x) | play 36 | Sonnet/Sonnet | 1+1+0 | PR opened 2027-01-01 01:25, merged 02:17 | 0 (no cards); mistakes found: 0 that block, 1 older look gap (land colours) carried, 1 CI check failed once and passed on re-run (cause not found), 0 after merge so far | not measured |
| Type picker, land colours, small screen fixes (2x) | play 37 | Sonnet/Sonnet | 1+1+0 | merged 2027-01-01 03:11 | 0 (no cards); mistakes found: 0 that block, 2 small ones carried (no card name while paying for a commander; a part-paid price beside the printed one), 0 after merge so far | not measured |
| Auras, cycling, group bonuses, prowess, exalted, modes (2x) | compiler 41 | Opus/Opus (the ruling says Sonnet; Duet's threads run on Opus) | 1+1+0 | 2027-01-01 01:35 (build started) – 03:13 | corpus +473 (5485); mistakes found: 0 in the compiler, 1 in review in the engine (Infernal Scarring: a given "dies" ability isn't seen when one creature is destroyed, 0.3.86 to 0.3.90; out at the next re-pin until mended), 0 after merge so far; the second 50 random cards read, all right, which makes the user's 100 | about $23: build $11.56, review about $11 (estimates) |

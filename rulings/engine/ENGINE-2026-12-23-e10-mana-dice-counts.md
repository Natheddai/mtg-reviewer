# Engine ruling — E10: mana, dice and counted amounts

Date: 2026-12-23 · **Builder model: Opus. Reviewer model: Opus** (START §10.1: new DSL schema shapes). **Walkthrough: no.** Nothing here needs casting, replacement, layers, copy, pause/resume or a new kind of decision; a row that turns out to need one is dropped.
Advances: ROADMAP milestone 3. **Starts when the code-map slice is on `main`** (after E9b), beside the compiler slice. Base read for this ruling: E9b head `911269f`, 0.3.58, DSL v0.41.
Tests, random games, process and report: `notes/engine-slice-checklist.md` in mtg-reviewer. Only what is special to this slice is below.

**In plain terms:** the engine gets back to its old speed, then learns nine more deck cards (eleven if there is room), five of them for Vrondiss, the deck furthest behind. What could go wrong: an ability that loads but quietly does too little, which is what step 2 closes.

## Step 1: speed (its own commit, before any card)
Time per game action rose from 0.66 ms (0.3.52) to 2.07 ms, over the user's 25% limit (`reports/2026-12-23-1f6c36a.md`).
- **Cause, profiled for this ruling** (`dotnet-trace`, seeds 0-11): about 70% of the games' time is `CheckStory` → `StoryHolds` (`EngineE8a.cs`). After every event it works out, through all the layers, whether each permanent on the battlefield has storied, for each player.
- **Trial:** returning early when no permanent's own definition has storied and no continuous effect gives it took the same 12 games from 95.1 s to 33.9 s, with identical reach counts. That suggests about 0.74 ms per action. It was a trial in a scratch copy, not a finished fix.
- **Do:** that fix or a better one. It must still see storied from a copy, a token and a granted keyword, and lose it with "loses all abilities" (702.195a, c). `fuzz-digest` must be identical before and after. Report time per action before and after on one machine, seeds 0-249, next to 0.66.
- **Required test (ruling 2026-06-29):** the enduring story is gained at exactly the same moment as before the fix, including when the third permanent enters and leaves right away.
- Profile once more only if it is still above 0.83 ms; then report the next cause, don't chase it. Expect this step to take a small part of the session, so the card list isn't cut for it.

## Step 2: triggers that quietly do too little (before the cards; Sword of Hours and Puzzlebox need it)
All three were played for this ruling on `911269f`:
| Shape | What happens | Right |
|---|---|---|
| Rakish Heir: "a Vampire you control deals combat damage to a player, put a +1/+1 counter on it" | triggers, no counter | one counter on that Vampire. In `EngineWatchers.cs` the combat `dealsDamage` watcher calls `QueueWatcher` without `objects` (user's card check, point 6: confirmed) |
| "draw that many cards" on the same trigger, 2 damage | draws 1 | draws 2: that call passes no `amounts` either |
| "whenever you roll one or more dice, put that many counters", rolled 16 | 1 counter | 16: `DetectRollTriggers` stamps no amount |

Pass the source and the amount at each of these. Then close the hole: the constraints `eventAmountNeedsDamageEvent`, `eventAmountNeedsTrigger` and `eventAmountIsDamage` look only at a field called `amount`, so `count` slips past them. **An event reference ("it", "that much") that its event doesn't supply is refused by name**, wherever it stands. Look at the `amountAtLeast` call too, which passes players but no source or amount.

## Step 3: cards
| # | Card (deck) | Passes today | To build | CR |
|---|---|---|---|---|
| 1 | Savage Ventmaw (V) | one colour of mana from an attack trigger | {R}{R}{R}{G}{G}{G} from one trigger; "until end of turn, you don't lose **this** mana as steps and phases end" | 106.4, 500.5, 514.2 |
| 2 | Component Pouch (V) | removing a component counter; two mana of different colours as fixed pairs | a results table in an activated ability; putting named counters from one | 706.3a-b, 122.1 |
| 3 | Vexing Puzzlebox (V) | any colour plus a d20; removing 100 counters and searching | counters equal to the result (step 2) | 706.2, 706.4, 605.1a |
| 4 | Sword of Hours (V) | the attack counter; a d12 on combat damage | "if the result is greater than the damage dealt or is 12"; double the +1/+1 counters | 701.10e, 706.4 |
| 5 | Three Tree City (S) | choosing a type; one chosen colour, fixed amount | that much mana, the amount counted on resolution | 605.3b, 608.2h |
| 6 | Arena of Glory (D) | tapped unless you control a Mountain; {R}{R} that gives haste to a creature spell | exert as a cost: it doesn't untap in the next untap step of the player who exerted it | 701.43a-c, 502.3, 106.6 |
| 7 | Sphere of Safety (F) | a fixed attack tax | a counted attack tax | 508.1h |
| 8 | Duergar Mine-Captain (D) | the {Q} cost, hybrid mana | attacking creatures get +1/+0, whoever controls them, set fixed on resolution | 107.6, 302.6, 611.2c |
| 9 | Balin, Loremaster (D) | itself or another Dwarf entering; an optional fixed discard | discard your hand; X = cards discarded this way, for the draw and the damage; "if you have an enduring story" on an effect | 701.9a, 608.2c, 608.2h, 702.195b |
| 10 | **If room:** Banishing Slash (S) | — | up to one target artifact, enchantment or **tapped** creature; then the token if you control an artifact and an enchantment | 115.6, 608.2b-c |
| 11 | **If room:** Underdark Rift (V) | the d10 | exile this land as a cost; target goes into its owner's library just beneath the top X | 401.7, 903.9b |

D = Dain, F = Frodo, S = Slow Samurai, V = Vrondiss. "Passes today" was checked with trial cards; row 10 was refused in the forms tried. Build order 1-9, then 10, 11.

**Risky cases:**
- **Row 1:** other mana in the pool still empties. The kept mana survives combat, a second combat phase and Ventmaw leaving (ruling 2015-02-25), and is gone next turn. Partly spent, the rest stays. It is an ordinary triggered ability that uses the stack (605.1b needs a mana ability to trigger it).
- **Row 3:** the Puzzlebox ability is a mana ability although it rolls (ruling 2022-06-10): usable while paying for a spell, no response possible, and its own roll triggers the counters, which wait until a player would get priority (603.3). An ignored die doesn't count; a number added to the roll does. **Required tests:** each of these four, citing the ruling. Nothing may roll a die in a preview or an affordability check (I24).
- **Row 4 (rulings 2021-07-23, required tests):** the creature died in the same damage: the d12 is still rolled, nothing is doubled. Doubling means putting that many more counters on it, so replacement effects apply (701.10e). Double strike triggers twice, each roll compared with its own damage. Also: equal to the damage is not greater; a 12 always counts; zero counters stay zero.
- **Row 5:** zero creatures of the type gives no mana. `check-card` can't play a land that asks for a choice as it enters ("land did not enter the battlefield"); the engine asks correctly. Fix the checker.
- **Row 6:** each creature spell the mana helps pay for gains haste (ruling 2024-06-07). Exerting twice before that untap step is one skipped untap. If another player controls the land at that player's untap step, it untaps. The logged untap event must say what stayed tapped, so replay needs no guess (I3, I4).
- **Row 7:** X counts Sphere itself, is read when attackers are declared and is locked in then; two Spheres add up; the defender's enchantments count, not the attacker's.
- **Row 8:** an untapped or summoning-sick Captain can't pay {Q}, unless it has haste (rulings 2008-08-01). A creature that attacks later gets nothing.
- **Row 9:** the hand is discarded as one event. An empty hand may be "discarded": X is 0. Decline: X is 0, no damage event. The story is checked as that part resolves.
- **Row 10:** the only target became illegal: no token either; no target chosen: the token part still happens; one artifact enchantment satisfies both halves (rulings 2022-02-18).
- **Row 11:** fewer than X cards: on the bottom (ruling 2021-07-23). A commander may go to the command zone instead (903.9b). A token is gone. If this needs more than a position on the existing zone-change event (I5), drop it.

**Code map entries (`docs/CODE_MAP.md`):** `effect addMana`, `effect rollDice`, `trigger rollsDice`, `trigger dealsDamage`, `effect addCounters`, `cost removeCounters`, `static attackCost`, `cost untap`, `effect untap`, `effect pump`, `cost discard`, `effect discard`, `condition enduringStory`, `effect choose`, `instead choose`; for rows 10-11 `effect destroy`, `effect moveZone`, `instead moveZone`.
**Search for the rest** (not entries): mana emptying at step end, dice `results` and `diceResult`, `eventAmount`, `triggerObject`, the `count` amount, the untap step. The map can miss a helper: the die roll itself is `RollDiceNow` in `EngineDice.cs`.

## Step 4: guards and carried findings
0. **Two small fixes from the code map review:** tag `RollDiceNow` with `// map: effect rollDice`; `tools/session-check.sh` must not report "success" for a commit that has no `test` check-run (a conflicted pull request gets only `lint`).
1. **Test copies against real cards** (user, 2026-12-23). Vendor `relay/engine-card-data-20261127/` from mtg-reviewer unchanged, with its hash list, into the test data. The engine never reads the compiler: this is a cut of the same Scryfall file the compiler uses, made by the reviewer. One test: every test card with a real name matches it in name, cost, types, power/toughness and `text`, and any difference fails.
   - `text` proves only that the right words are there. The reviewer still reads the abilities against them.
   - A comparison for this ruling found **15 of 104 wrong in cost, type or size:** Eiganjo Exemplar, Warchanter Skald, Thunderbreak Regent, Electrostatic Infantry, Erebor Flamesmith, Seven-Tail Mentor, Wrathful Red Dragon, Indebted Samurai, Dragonmaster Outcast, Colossal Majesty, Gimli of the Glittering Caves, Dragonborn Champion (also lacks trample), Hoard-Smelter Dragon, Imperial Subduer (2/3, really 3/2), The Lonely Mountain.
   - **Only part of the card:** Opal-Eye, Abandoned Air Temple, The Lonely Mountain; check Dwarven Mine ("other Mountains").
   - Complete each, or give it a made-up name if the test wants the simple version. Cards written inside test code (36 real names) count too.
2. **Rotation:** add these cards as groups after the existing ones and keep the 1,000 games. Seven older cards are played but never use their ability (Dragonborn, Takeno, Argentum, Chronicle of Victory, Door of Destinies, Vanquisher's Banner, Koll): give them what they need in the rotation.
3. From `ENGINE-2026-12-23-88f85e1-review.md`: finding 4 (its missing tests; also answer a colour question with a real creature type). From `ENGINE-2026-12-23-b87e790-review.md`: finding 3 (a few statics tested with fixed numbers) and finding 4 (the story-gate check must fail when a bonus only affects others).
4. **If room:** F1 of `ENGINE-2026-12-23-f4da175-review.md`: one trigger gives one target +N/+N **and** a keyword. It is the only blocker of 20 cards, and row 4 already touches triggered lists.
5. Left out, on purpose: schema version gaps (finding 6 of both reviews) and mutation coverage (finding 7) wait for the schema review after milestone 3; changeling gets its own slice; `Describe.cs` wording comes before the soft release. Already done by E9a/E9b: chosen type without a choice, Orcrist, the E9a review's tests.
6. From the E9b review (`ENGINE-2026-12-23-8fb1b03-review.md`): paste in the six tests of `notes/e9b-review-probes.cs.txt` (all passed at `8fb1b03`; rename `Test_Probe_` to `Test_E9b_`), and cite Ori's own rulings (2026-06-29) instead of the 2024-11-08 one.
7. **If room**, from the compiler's C8e report: a `dies` trigger can't say "this creature or another X" (`selfOrAnother` exists for `entersBattlefield` only), nor filter X by power, toughness, keyword or several subtypes. Add it, reading the creature as it last existed (603.10a). In "this creature or another creature with power 5 or greater" its own power doesn't matter (Mycoid Shepherd, ruling 2009-05-01). And let `check-card` drive Loran's `anyOf` target. The report's third request, a chosen type without a choice, is done (E9a).

If the session runs short, drop in this order: 4.7, 4.4, rows 11 and 10, row 9. Steps 1, 2 and 4.1 are not optional.

## Versions
Next free engine version and DECISIONS ID. **DSL v0.42, and it stays open** until the next compiler hand-off: the engine slice after this one adds to it (user, 2026-12-23: one DSL version per compiler hand-off).

## Beside this slice: real ward (702.21a)
It can run beside E10 as the second of the pair: its area is becoming a target, trigger placement and payment on resolution, and nothing here changes those. Conditions:
- E10 owns the version, DSL, HANDOFF, contract and `dist/`; ward takes them after E10 merges.
- E10 leaves alone `WardOf`, how a trigger's targets are offered, and payment on resolution. Ward leaves alone the `dealsDamage` and dice watchers.
- Ward needs its own ruling and a walkthrough first (another player pays as an ability resolves). Put Esper Sentinel (Samurai) in it: "unless that player pays {X}" is the same mechanism.

## Readings without an official ruling: agreed by the user, 2026-12-23 23:19Z
1. **Sword of Hours, damage split:** a trampling creature deals 3 to a blocker and 4 to the player at once. One roll, compared with all 7. (Double strike gives two rolls.)
2. **Vexing Puzzlebox, several dice at once:** the results are added up, so 5 and 9 give 14 counters. No card built so far for your decks rolls two dice at once.
Record both in `INTERPRETATIONS.md` as agreed by the user, 2026-12-23.

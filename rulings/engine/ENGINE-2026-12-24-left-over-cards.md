# Engine ruling: the nine left-over cards

Date: 2026-12-24 · **Builder model: Opus. Reviewer model: Opus** (casting, alternative costs, pause and resume, new kinds of question). **No new plan and no new walkthrough:** each card is built from the ruling and walkthrough it already has, named below; both were checked on 2026-12-24. Where the code contradicts one, stop and say so.
Advances: ROADMAP milestone 3. Base: 0.3.66 (casting while resolving, `ENGINE-2026-12-24-a3be3f9-review.md`). Tests, random games, process and report: `notes/engine-slice-checklist.md`.
Order by the user (12-24): "as few slices as fit one build session each, most deck cards first".

**In plain terms:** nine cards that earlier slices planned and left out. The first slice planned six deck lines and built four; the second and the third have three each. What could go wrong: a second way to pay that is offered when it isn't legal, or special mana spent on the wrong thing.

**One slice at a time, one build and one review session each.** A card that doesn't fit is dropped whole, in the order given, and moves to the next slice.

## Slice 1: other ways to pay, and the two Banners
**Step 0, first: the suggested payment wastes life** (old, since 0.3.42; **Norn's Annex, Frodo**). When mana can't pay every {W/P}, the engine suggests as **few** sources as possible and takes the rest as life, down to 0. Played: 3 attackers, 6 life, two creatures that can make {W}: it suggests neither, the player pays 6 life and loses. Paying one symbol with life was enough. Play's bots take the suggestion as it is.
- Wanted: the suggestion that takes the **least life**. Every payment that is legal today stays legal, 40 attackers stay quick (57 ms today), and a declaration that only death can pay for is still offered (119.4 allows paying down to 0).
- `PlannedPreferringMana` (`EngineAffordable.cs`) serves attacks and spells. For a spell, `SourcesRequest` also skips the question when the mana in the pool and life pay already; ask it when a source would save life.
- Test to paste, fails today: `notes/cast-while-resolving-review-probes.cs.txt`, part 1.

| # | Card (decks) | Ruling: row | Walkthrough |
|---|---|---|---|
| 1 | **Winds of Abandon** (F, S) | `ENGINE-2026-12-24-modes-cast-choices.md` row 4 | `ENGINE-2026-12-24-modes-walkthrough.md` §1, §2, §6 |
| 2 | **Kentaro, the Smiling Cat** (S) | `ENGINE-2026-12-24-x-costs.md` row 7 | `ENGINE-2026-12-24-x-costs-walkthrough.md` §6 |
| 3 | **Prismatic Strands** (F) | modes ruling row 6 | modes walkthrough §1, §6 |
| 4 | **Konda's Banner** (S) | `ENGINE-2026-12-24-auras.md` card 4, reading 3 | `notes/aura-walkthrough.md` §7 |
| 5 | **Banner of Kinship** (S) | `ENGINE-2026-12-24-convoke.md` row 4 | `notes/convoke-walkthrough.md` §9 |

**Why together:** rows 1 to 3 are the same change, "the base cost of the chosen way" in `SpellTotal`, which still knows only `free`. Build that once, before row 1. The Banners are small and touch none of it.
**Drop first:** row 5, then row 4, then row 3. Rows 1 and 2 belong together and never drop.

**State 2026-12-24:** step 0 and rows 1 to 3 are built (engine PR 44, 0.3.67, D101; review `ENGINE-2026-12-24-c7c5fcb-review.md`). Rows 4 and 5 didn't fit: slices 2 and 3. Banner of Kinship moved from slice 2 to slice 3 when the user's request (step 0b) came in: slice 1 fitted three cards and one step.

## Slice 2: what is being ordered, mixed mana, Konda's Banner (three deck lines)
**Step 0, small, first** (from the review of slice 1; tests in `notes/left-over-1-review-probes.cs.txt`, part 2):
- With Kentaro, X in a Samurai spell's own mana cost is 0 and isn't asked (107.3b). `ContinueCastChoices` skips the question for the `free` way only; every way that doesn't pay the mana cost needs it.
- Add the test for tokens and a commander exiled by Winds of Abandon; it passes today.
- `src/CHANGELOG.md`: the old entry about gate 2 reads "CI skips `reports/`+`rulings/`" again.

**Step 0b, small: say what is being ordered** (user, 2026-12-24 20:30 UTC, from the first test game; closes A-4 in `PLAYER_API.md`).
- **Goal:** when a player orders triggers or replacement effects, each item says what it is. `TriggerOrderRequest` and `ReplacementOrderRequest` give only opaque ids today. Give each item its **source card's name**, its **ability text**, and **what set it off** where the engine knows that, so that two triggers of one card can be told apart.
- **Limits:** show nothing hidden from that player; add to the player API without changing existing fields; ordering and results stay as they are.
- **Done when** a test covers two different cards, two triggers of one card, and a hidden-information case.
- Where to look: `QueuedTrigger` already holds the source (with its last known information, so a source that has left still has a name) and `TriggeringEventSeq`, the event that set it off; `Describe.cs` has the sentences of each ability. A replacement entry holds its source and its definition. Every place that asks one of the two questions gives the items, the ones after a player has left too. Judge "hidden" for the player who is asked: a face-down or drawn card in the event that set it off is not named; a replacement entry can carry a hidden object id (O-37).
- Existing logs without the new field must still replay.

| # | Card (deck) | Ruling: row | Walkthrough |
|---|---|---|---|
| 1 | **Klauth, Unrivaled Ancient** (V) | {X} ruling row 5 | {X} walkthrough §5 |
| 2 | **Crucible of the Spirit Dragon** (V) | {X} ruling row 6 | {X} walkthrough §3, §5 |
| 3 | **Konda's Banner** (S) | `ENGINE-2026-12-24-auras.md` card 4, reading 3 | `notes/aura-walkthrough.md` §7 |

**Why together:** rows 1 and 2 share one new question, a mix of colours, and mana for Dragons' abilities; they belong together and never drop. Konda's Banner is small and touches none of it. **Drop first:** row 3; the steps 0 and 0b never.

**State 2026-12-24:** steps 0 and 0b and rows 1 and 2 are built (engine PR 45, 0.3.68, D102, PlayerApi 1.24.0; review `ENGINE-2026-12-24-fa3fc83-review.md`). Row 3 is not started: slice 3.

## Slice 3: labels, Depala, the two Banners (three deck lines, a fourth if there is room)
**Step 0, small, first** (from the review of slice 2; both tests are in `notes/left-over-2-review-probes.cs.txt`, part 1, and fail on 0.3.68). Only words change: no ids, no order, no results, no player API fields.
- **Path of Ancestry (V):** the item of its scry reads "When you do, scry 1." and "Path of Ancestry became the target of [the spell]". Wanted: "When that mana is spent on …, scry 1." and "[player] cast [the spell]". `TriggerCause` (`EngineOrderItems.cs`) takes every trigger without an ability of its own that cites a cast for ward; only ward is.
- **Duergar Hedge-Mage (D):** its two triggers always come together, and both items show the whole card with "(an ability this text doesn't describe yet)", word for word the same. Teach `Describe.cs` the triggered "destroy target [type]", with "you may" and its "if". That also gives a text to Argentum Armor (F) and most of the 19 supported cards the probe lists.
- While in `Describe.cs`: Buried Ruin's text drops the word "artifact" (F).

| # | Card (deck) | Ruling: row | Walkthrough |
|---|---|---|---|
| 1 | **Depala, Pilot Exemplar** (D) | {X} ruling row 8 | {X} walkthrough §7 (and §5, "Reveal and choose") |
| 2 | **Konda's Banner** (S) | `ENGINE-2026-12-24-auras.md` card 4, reading 3 | `notes/aura-walkthrough.md` §7 |
| 3 | **Banner of Kinship** (S) | `ENGINE-2026-12-24-convoke.md` row 4 | `notes/convoke-walkthrough.md` §9 |
| 4 | **Mystic Forge** (F), only if there is room | `ENGINE-2026-12-24-play-from-exile.md` row 4 | `notes/play-from-exile-walkthrough.md` §7 |

**Where to split:** after row 3. Slice 1 finished three cards and a step, slice 2 two cards and two steps, so four cards and a step are probably too much for one session. Each row stands alone and is one deck line, so the order is by size.
**Mystic Forge is all or nothing** (half of it would leak a hidden card). If it doesn't fit, it goes into the slice after token copies, with the small separate shapes: a slice for one card costs a whole build and review.
**Drop first:** row 4, then row 3. Step 0 never drops.

**State 2026-12-24:** step 0 and rows 1 to 3 are built (engine PR 46, 0.3.69, DSL v0.45, D103, PlayerApi 1.25.0; review `ENGINE-2026-12-24-3b3e5b5-review.md`). Row 4, Mystic Forge, is not started and goes to the slice with Mosswort Bridge (`notes/engine-order.md`), by its own row and walkthrough here. With that this ruling is done.

F = Frodo, S = Slow Samurai, V = Vrondiss, D = Dain.

## What casting while resolving left (0.3.66, read in the code)
- **A second alternative cost is never offered on a free cast** (118.9a). `SubmitFreeCast` fixes the way to `free` before the first question; overload, Kentaro's way and flashback must respect that. One test each: Rishkar's Expertise with Winds of Abandon in hand offers the printed text only, and needs a target; with a Samurai spell and Kentaro in play it is free.
- **`FreeCastOptions` is a third place that says what can be cast**, beside `BeginCast` and `CastableNow`. It asks for the printed targets, which is right there. The modes walkthrough's "three checks before the first question" don't include it: leave it alone.
- **`RunCastPay` looks for the caster and the card once more after a cost that waited.** Flashback's tapped creature is paid there: tap it once, also when the payment is entered a second time.
- **Prismatic Strands reads a gone source's colour:** a damage event now carries it (`DamageDealtEvent.GoneColors`, read by `DamageSourceView`). Nothing to build, one test.
- **Costs with many equal hybrid symbols** are listed once per count (`DistinctResolutions`). Use it, not `Resolutions`, in anything new that tries the ways to pay.

## What the ways to pay left (0.3.67, read in the code)
- **One list, `WaysToCast`** (`EngineCastWays.cs`), says in which ways a card can be cast from where it is; the offer, `BeginCast`, the price and the question read it. Mystic Forge adds a place to cast from, not a way: its card gets the ordinary ways (overload too), never flashback.
- **`Costs.SpellTotal` takes the way's name** in place of `free`. Restricted mana (rows 1 and 2) isn't touched by it.
- **Trap: a new target word changes older cards.** A word in `V06Tables.Shorthands` is put in place of its selector in every card that has that selector; in slice 1 this made the engine refuse four supported cards. After adding one, search `ReduceEffects` for the paths that need the selector whole, and run the test `ExileUntilWordTests`. The reviewer compares all supported cards.

## What the names and the mixed mana left (0.3.68, read in the code)
- **`MayName` (`EngineOrderItems.cs`) asks `VisibleTo`.** Mystic Forge makes the top card visible to its owner; the names follow by themselves. `MayName` also names a card to its **owner** wherever it is (A-3). I found no question today that orders something about an unknown card of one's own library, except one's own commander being drawn, which 903.9b asks about anyway. A card that moves cards from the top of a library to a graveyard would change that: then a card in its owner's library must read "a hidden card".
- **A new trigger site must hand over its ability** (`ability: tr` in `QueueTrigger`), or its item shows the whole card's text and may name the wrong cause.
- **Every check of an activation's cost counts the pool through `PoolForAbility`.** A payment as something resolves doesn't: restricted mana never pays it.
- **A shape for one kind of ability no longer catches another** (`ReduceEffects`, triggers only).

## Records
DSL v0.44 is open unless STATUS says it was handed off (then v0.45): C12 closes it, so look again just before the push. Next free: DECISIONS D103, engine 0.3.69, PlayerApi 1.25.0 (only if a question or a field is new). Say in the report what Play's bots must answer that is new.

## Readings for the user
None new. The rulings named above hold their own, each with a rule number or a Wizards ruling.

## After these
Token copies (Helm of the Host, Cadric): `ENGINE-2026-12-24-token-copies.md`. Then the small separate shapes: `ENGINE-2026-12-24-small-shapes.md`. Both are their own walkthrough.

# Engine ruling: the nine left-over cards, in two slices

Date: 2026-12-24 · **Builder model: Opus. Reviewer model: Opus** (casting, alternative costs, pause and resume, new kinds of question). **No new plan and no new walkthrough:** each card is built from the ruling and walkthrough it already has, named below; both were checked on 2026-12-24. Where the code contradicts one, stop and say so.
Advances: ROADMAP milestone 3. Base: 0.3.66 (casting while resolving, `ENGINE-2026-12-24-a3be3f9-review.md`). Tests, random games, process and report: `notes/engine-slice-checklist.md`.
Order by the user (12-24): "as few slices as fit one build session each, most deck cards first".

**In plain terms:** nine cards that earlier slices planned and left out. The first slice finishes six deck lines, the second four. What could go wrong: a second way to pay that is offered when it isn't legal, or special mana spent on the wrong thing.

**One slice at a time, one build and one review session each.** A card that doesn't fit is dropped whole, in the order given, and moves to the next slice. If any are left after slice 2, they are one more short slice from this page.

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

## Slice 2: mixed mana, {X} as something resolves, the top of your library
| # | Card (deck) | Ruling: row | Walkthrough |
|---|---|---|---|
| 1 | **Klauth, Unrivaled Ancient** (V) | {X} ruling row 5 | {X} walkthrough §5 |
| 2 | **Crucible of the Spirit Dragon** (V) | {X} ruling row 6 | {X} walkthrough §3, §5 |
| 3 | **Depala, Pilot Exemplar** (D) | {X} ruling row 8 | {X} walkthrough §7 |
| 4 | **Mystic Forge** (F) | `ENGINE-2026-12-24-play-from-exile.md` row 4 | `notes/play-from-exile-walkthrough.md` §7 |

**Why together:** rows 1 and 2 share one new question, a mix of colours, and mana for Dragons' abilities. Rows 3 and 4 stand alone.
**Drop first:** row 4 (half of it would leak a hidden card), then row 3. Rows 1 and 2 belong together. Anything slice 1 dropped comes in after row 2.

F = Frodo, S = Slow Samurai, V = Vrondiss, D = Dain.

## What casting while resolving left (0.3.66, read in the code)
- **A second alternative cost is never offered on a free cast** (118.9a). `SubmitFreeCast` fixes the way to `free` before the first question; overload, Kentaro's way and flashback must respect that. One test each: Rishkar's Expertise with Winds of Abandon in hand offers the printed text only, and needs a target; with a Samurai spell and Kentaro in play it is free.
- **`FreeCastOptions` is a third place that says what can be cast**, beside `BeginCast` and `CastableNow`. It asks for the printed targets, which is right there. The modes walkthrough's "three checks before the first question" don't include it: leave it alone.
- **`RunCastPay` looks for the caster and the card once more after a cost that waited.** Flashback's tapped creature is paid there: tap it once, also when the payment is entered a second time.
- **Prismatic Strands reads a gone source's colour:** a damage event now carries it (`DamageDealtEvent.GoneColors`, read by `DamageSourceView`). Nothing to build, one test.
- **Costs with many equal hybrid symbols** are listed once per count (`DistinctResolutions`). Use it, not `Resolutions`, in anything new that tries the ways to pay.

## Records
DSL v0.44 is open unless STATUS says it was handed off (then v0.45). Next free: DECISIONS D101, engine 0.3.67, PlayerApi 1.23.0. Say in the report what Play's bots must answer that is new.

## Readings for the user
None new. The rulings named above hold their own, each with a rule number or a Wizards ruling.

## After these two
Token copies (Helm of the Host, Cadric), then the small separate shapes. **Neither has a ruling yet;** `ENGINE-2026-12-24-cast-while-resolving.md`, "Deck cards no plan covers yet", says only what blocks each card. The token copy ruling and its walkthrough (copying needs one) have to be on `main` before slice 2 merges: the reviewer of slice 1 writes them.

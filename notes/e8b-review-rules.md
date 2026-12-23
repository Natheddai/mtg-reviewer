# E8b review, rules half (engine PR 32, head 88f85e1)

Method: read the ruling's shape table and process, `EngineE8b.cs` whole, the engine-file diffs against main (not Dsl*, Describe, tests), and the nine shape files against the Oracle text in mtg-compiler `data/oracle`. **By reading only: nothing was built or run.** Stopped at the context cap. No blocking finding so far; items 2-4 are not finished, so this is not an approval.

## Findings
- **R1 (not blocking for the engine code; settle before the merge).** `e8b-orcrist.json` is not Orcrist. Oracle: {3}, "Equipped creature gets +2/+2 and has trample", equip {3}. The file: {2}, no +2/+2 or trample, equip {2}. Its trigger matches. So this file is no evidence that the whole card works. Next part: run `check-card` on the full card, and have the file corrected. If the full card fails, R1 becomes blocking.

## Checked, no problem seen
1. **Look (701.20e, 701.20a, 609.3, 608.2c-d).** Fewer cards or an empty library handled; cards and filter re-read at the answer; only a taken card is revealed; the rest re-checked, random order logged, not a shuffle (701.24a). Entry choice read from the permanent or its logged entry (607.2d); none chosen matches nothing. The question goes to the looker, and its cards are added to that seat's visible ids.
2. **Pay (118.12, 118.3, 605.3, 608.2g).** Not offered when unaffordable; nothing committed before the last answer; "if you do" / "when you do" read the payment made. Another player leaving re-asks or counts as declined (800.4a).
3. **Choose a word (608.2d, 105.4, 205.3m).** Asked on resolution, illegal word rejected, bound for the rest of that list only.
4. **Put back (401.4).** First chosen ends on top; fewer cards handled.
5. **Life gain (119.9, 702.15e).** One event per change that raises the total; one per lifelink source.
6. **Text of the other eight shape files** matches Oracle: Dáin's Company, Herald's Horn, Gathering Stone, Dawn of Hope, Ancestral Katana, Brave the Elements, Feat of Resistance, Brainstone.
7. **"When you do" (603.12).** Queued once, only if paid, through the same method as Thorin, with `reflexive: true`.
8. **PlayerApi 1.12.0.** Two new questions, LibraryLook and ChooseWord. Bots must also handle `Ordered` on ChooseObjects and payments with `SourceStackId`, which can't be cancelled.

## Left for the next part
- R1's full-card run.
- Bifur: the code that reads `reflexive` (603.2d) was not opened; only the flag being set was seen.
- Look-back on leaves and dies triggers (603.10): not looked at.
- Hidden information: that other seats' views and the log view omit the look and the ordered-hand question was not traced or run.
- PlayerApi: `PermanentView.Ward` now shows `WardPayment` (what an opponent is charged). Not checked, and not in the ruling's table.
- Changeling cards on top of the library against the chosen type (702.73a); `LibraryMatches` reads printed subtypes.
- Brave the Elements' group being fixed on resolution (611.2c), and protection dropping Equipment (702.16d): not traced.
- Dsl/DslV06 loader diffs, Describe, docs/PLAYER_API.md.

# Part 2 (head 88f85e1; built locally, checker and named tests run)

**No blocking finding.**
- **R1 closed, not blocking.** The full Orcrist ({3}, +2/+2, trample, trigger, equip {3}; compiler's Oracle text) gives `check-card` exit 0, pass (cast, equip), and `describe` reads right. That smoke run does not deal combat damage; the trigger is the shape file's, unchanged. Still correct `e8b-orcrist.json` to the real card.
- **Hidden information (701.20e): ok.** Only the looker gets the request; `Test_E8b_Look_HiddenFromOtherSeats` (run, passes) finds seat 1's view, request and card facts the same with the hidden cards permuted. The ordered-hand question also goes only to its own seat; read, not separately run from another seat. Limit: the raw engine log is complete by design and holds the decisions and `LibraryBottomedEvent`. No log member was found on the seat surface (one grep), so Play must never show the raw log to a seat.
- **Bifur (603.2d, 603.12): ok, by reading.** Both "when you do" paths (WhenPaid, Thorin) use `QueueReflexive`, which passes `reflexive: true`; `QueueTrigger` returns before either route to `QueueExtra`.
- **Ward shown: intended.** `docs/PLAYER_API.md` and the 1.12.0 note say so: the view now shows what an opponent is charged, by the same `WardPayment` the cost uses. Only the ruling's table omits it. Not blocking.
- **Brave the Elements (611.2c): ok.** `Test_E8b_Brave_ColourChosenGroupLocked` run, passes.
- **Protection and Equipment (702.16, 704.5n): ok.** `Test_E8b_Feat_YourOwnEquipmentOfTheChosenColourFallsOff` run, passes. Brainstone order test (401.4) also passes.
- **R2 (not blocking, not new in this PR).** Grep finds no changeling (702.73a) in the engine sources or shape files, so a look for a chosen type can't count such a card by that ability. Needs its own slice before changeling cards are supported.

## Left
Card loader diffs (Dsl, DslV06, DslV06Tables), Describe, the rest of docs/PLAYER_API.md. CI was not checked here.

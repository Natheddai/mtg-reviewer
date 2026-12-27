# Engine review — E8b walkthrough, branch `claude/project-thread-liq6df`, head `24c2ddb` (planned 0.3.56, DSL v0.39)

Date: 2026-12-23. **Builder model: Opus. Reviewer model: Opus** (as `ENGINE-2026-12-23-e8b-library-payment-colour.md` names). T2 walkthrough review: read in full against the ruling, the CR (`MagicCompRules_20261106.txt`), the nine cards' oracle texts and their Wizards rulings (Scryfall bulk file of 2026-11-13); code claims spot-checked at `24c2ddb` (code as at `f4da175`). No pull request, no CI run on the branch (design only).

**In plain terms:** the design for looking at the top of your library, paying in the middle of an effect, and choosing a colour or creature type is sound. Opponents learn nothing they shouldn't. All nine cards are covered in full. Nothing is needed from the user.

**Verdict: approved; build as written, with W1-W6 below.** Code still waits for E7b's pull request (ruling, step 2).

## Checked
- **Ruling committed verbatim** (`846984b`, byte-equal); the branch adds two documents and no code.
- **Row 1:** asking even when nothing is eligible is right (701.20e; Horn 2017-08-25: you still look with no type chosen). Declining a matching card and still putting it into the graveyard is allowed (Gathering Stone 2025-11-17), and `topOrGraveyard` does that. The random bottom order is stated in the log (I8) and shown to nobody; not a shuffle (701.24a); reordered cards stop being known (701.20d).
- **Rows 2, 3:** the payment is a cost paid on resolution, and "if you do" reads the choice (118.12, INT-49); not offered when unpayable (118.3, 608.2d); mana abilities only (608.2g, 605.3a); one payment per resolution (Dawn of Hope 2018-10-05). "When you do" is a second trigger players can respond to (603.12; Katana 2022-02-18), not doubled by E8a row 10 (603.2d).
- **Row 4:** one trigger per lifelink source per damage group, amounts summed over its recipients (119.9, 702.15e; Dawn of Hope 2023-09-01). Combat lifelink is folded into the damage event and makes no `LifeChangedEvent`, so (a) and (b) can't both fire for one gain.
- **Row 5, 6:** colour chosen on resolution (Brave 2009-10-01, Feat 2014-09-20; 105.4, 608.2d), group locked (611.2c), nothing asked if the target is gone (608.2b).
- **Row 7:** order chosen by the owner and not shown (401.4); as much as possible with a small hand (609.3); the empty-library loss waits for the next state-based check (121.4, 704.3).
- **Row 8:** count read after the choice (608.2h); type from the official list (205.3m).
- **Resume and replay:** every answer is checked against live state (I18), the applier folds stated facts only (I4). A departed player: INT-11 as it stands.

## Findings (none blocks; each is part of the build)
- **W1 (after a player leaves).** `RecheckEffectChoiceAfterLeave` treats every effect it doesn't know as a move of chosen objects, and `RecheckPaymentAfterLeave` knows only a cast or an activation. Give look, choose-word, put-back and the resolution payment their own branches. Tests: another player leaves while each is pending, and for the payment, one where the leaver owned the only mana source (it then counts as declined).
- **W2 (restricted mana).** The pool check already skips "spend only to cast" mana (106.6). Pin it for a resolution payment: neither a restricted pile nor a source that makes one may pay Dawn of Hope's {2}.
- **W3 (one reflexive path, I9).** Thorin, Mountain-king already queues a reflexive trigger by hand in `Engine.cs`. The new `reflexive` node and Thorin use one queueing helper; Thorin's log facts stay the same.
- **W4 (source gone).** Reading the chosen type from the logged entry event: use one helper that respects `SandboxLogFloor` (D67: a sandbox reads only its own suffix). Not found means no choice, never an exception. Test: Herald's Horn destroyed with its trigger on the stack still finds the type.
- **W5 (seat view).** `RequestDefinitions` in `PlayerApi.cs` lists what each request shows its seat: add the look request, and correct the "battlefield (public)" note, since `ChooseObjectsRequest` now also carries hand cards. Hidden-information tests cover the pending request, the definitions and the view of every other seat.
- **W6 (reveal, declared gap).** Other seats can't see which card was revealed (701.20a says they should). Accepted under O-46, not solved here: at the finish, widen O-46's line to name Dáin's Company, Herald's Horn and Gathering Stone.

Citation to add beside 704.5n in row 5: 704.5m (an Aura of the chosen colour goes to the graveyard).

## Build parts, in order
One branch, one part at a time, each a fresh session if room is short: do the part with its tests, ablation and shape file, push `[skip ci]`, put what's left in the commit message. Every part also adds its words to `Dsl.cs`, `DslV06.cs`, `DslV06Tables.cs`, `Describe.cs`; new engine code goes in `EngineE8b.cs`. Read only your part's sections of the walkthrough.

| Part | Rows | Cards | Needs | Touches besides |
|---|---|---|---|---|
| 1. Choose a word | 5, 6, 8; `{chosen}` binding | Brave, Feat, Orcrist | E7b's head merged; add `Batch8bSince` | `Decisions.cs` (`ChooseWordRequest`), `EngineDiscard.cs` (W1), `AutoAdvanceCore`'s stop list, preview |
| 2. Top of library | 1 | Dáin's Company, Horn, Stone | part 1 (binding) | `Decisions.cs` (`LibraryLookRequest`), `Events.cs` (`LibraryBottomedEvent`), `Selectors.cs`, `PlayerApi.cs` (W5), preview; W1, W4 |
| 3. Pay on resolution, gain life | 2, 4 | Dawn of Hope | nothing | `EngineManaPayment.cs` (W1, W2), `EngineOptional.cs`, `EngineLists.cs`, `EngineWatchers.cs`, preview's field list |
| 4. "When you do" | 3 | Ancestral Katana | part 3 | Thorin's block in `Engine.cs` (W3), E7a's attach |
| 5. Put back on top | 7 | Brainstone | nothing | `ChooseObjectsRequest.Ordered`, `EngineDiscard.cs` (W1), `PlayerApi.cs` (W5) |
| 6. Finish | — | all nine through the checker | E8a on `main` (its F4 for Dáin's Company) | the shared files, `PlayerApi` minor, O-46 (W6), report, PR |

If part 2 or 3 fills a session, split it at a commit where the suite is green: part 2 before the graveyard choice, part 3 before row 4.

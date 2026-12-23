# E8b review, merge and tests half (engine PR 32, head 88f85e1)
No blocking finding so far; two checks still open (see Left).
**Checked**
- Merge bdacd30: the six listed fixes match git's own re-merge; nothing else was changed by hand. Cards, Effects, BatchE7aTests merged cleanly. No test name from either parent is gone; edits to older tests are version literals, two added log readers and one renamed one.
- b87e790 F1 (view reads WardPayment), F2 (casts and uses counted), F5 (tax locked in, both directions, with ablation): done. Reflexive triggers pass `reflexive: true`.
- Pool: `e8b-` added; a slice card with an ability that is never used fails the run.
- 0.39: both schema copies and both oracle copies identical; manifest says 0.3.56 / 0.39; all 138 shape files validate at 0.39.
**Not blocking**
1. The JSON schema accepts Brainstone at 0.38. Not checked whether the loader does (same kind as b87e790 F6).
2. The mutation test still skips most Horn and Gathering Stone mutants ("older gaps").
3. Eight older cards never use their ability in random games: own tests only, no gate. Add decks for them in a later slice.
**Test bodies (all 29 in BatchE8bTests read by eye, not run; helpers `Word`, `Next`, `Setup` not read)**
No blocking finding. Names match what is asserted. Tests end in ValidateState + replay equality. Pauses are real: look, sources, how to pay, put-back and the commander choice (903.9b) each assert that nothing moved before the answer. Ablations cover rows 1-8.
Ruling's refusals and special cases -> test:
- Illegal answers (I15): look `LookFour`, `Stone`; payment `PayFromSources`, `HowToPayIsAsked`; put-back `Brainstone_OrderIsYours`.
- Can't pay: not offered `PayFromSources`, `Katana_WhenYouDo`; restricted mana `RestrictedManaDoesNotPay`; declined `PayFromThePool`, `Katana_WhenYouDo`.
- Short or empty library `Look_ShortAndEmptyLibrary`; Treasure pays `SacrificedSourcePays`; own Equipment falls off `Feat_YourOwnEquipment...`; target gone `Feat_CounterThenProtection...`; zero creatures `Orcrist_TreasurePerCreature...`; hidden look `Look_HiddenFromOtherSeats`.
Not blocking (gaps in tests, no wrong behaviour seen):
4. Herald's Horn with no type chosen (ruling 2017-08-25): no test; every Horn test chooses one.
5. Row 7 hidden information: only checks that seat 1 isn't asked. Its view is not compared as in row 1's test, though the ruling asks for that.
6. Brave the Elements: the locked group is checked by its stored ids, not by a creature turning white later.
7. Gathering Stone's upkeep trigger: only the enters trigger is tested here (the Horn covers an upkeep look).
8. No test body here sends an illegal colour or type answer; check whether `Word` does.
**Left (stopped at the context cap)**
- Capabilities diff: not read.
- `lookBack` on the new leaves and dies triggers (603.10): not checked.
- Item 8's helper; the finisher's CI time note.
- CI run 51368453012: for the closing thread.

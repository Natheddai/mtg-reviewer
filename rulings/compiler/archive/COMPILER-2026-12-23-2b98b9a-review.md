# Review: compiler PR 21, C8c re-pin to engine 0.3.54 (head `2b98b9a`)
Reviewer: Sonnet, in two parts. Verdict: **approved**. CI on the head: test 3.10/3.13, corpus-line, lint all success (push and pull_request runs). Merged `63496ff`, 13:55 UTC.
- Ruling met for sections 1, 2 and 5: ruling first, verbatim; re-pin 0.3.54, DSL 0.37; all nine deck cards pass. Section 3 not done, as the ruling's Process section allows: parked in `notes/parked-c8c-section3.md`.
- `mtg_compiler/oracle_v06.py` ports the diff of `ManifestOracle.cs.txt` one for one (chosen `positionsSince`/`triggerSourceOf`, named counters, `removeKeywordGroup`).
- Cards against Oracle text: the nine deck cards and the report's 20-card sample all match. CR 702.11, 702.12, 702.21, 707.10 (copies aren't cast), 205.3, 301.5, 303.4, 611.2c, 605.1a.
- Numbers checked against the committed files: decks **Dain 50→52/79, Frodo 57→59/76, Samurai 42→46/73, Vrondiss 49→51/77** (pass bar met). Corpus **4068→4112**/32502 (44 gained, 0 lost).
- Test changes accepted: version strings, three new amount kinds, Shadowspear now supported, checker pin, corpus floor 143→133 (same seed draws other cards; 2000 old-corpus cards re-judged flip none).
- Published: `relay/compiler-decks-2b98b9a/`, `relay/compiler-card-status-2b98b9a/`.

## For C8d
- Boneclub Berserker, Borderland Behemoth, Earth Servant, Guidelight Synergist, Tempest Djinn are compiled correctly but refused ("+0/+0 not reflected on the source"): the 0.3.54 checker reads a counted boost as 0. Engine PR 31 (E8a) already fixes it (`EntryDelta`); they should pass after the re-pin to 0.3.55. Not an engine play fault as far as the code shows.
- Section 3 of C8c is parked, not part of C8d.
- Engine asks, unchanged: Sachi, Daughter of Seshiro; Seshiro the Anointed; Old Gnawbone; Steel Wrecking Ball.

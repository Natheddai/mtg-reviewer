# Compiler review: engine 0.3.91, one effect on any permanent a card describes (PR 43)

Verdict: **approve**, after one repair of tests. Reviewed at `07271f5`, repaired at `753efb9`, merged as `b953fa1`. Ruling: `COMPILER-2027-01-01-engine-0.3.91.md`.

**In plain terms:** 473 more cards, **6211** in all, none lost, and every one I read or played does what is printed. GitHub's tests first failed on three old answers; that is repaired and merged. Nothing is needed from you.

## The repair (`753efb9`), checked
All four points below are done as asked. Changed: two tests, one line of the paste file, the report and the hand-off; compiler, tools and `card-status.tsv` are the same byte for byte. Each of the two tests has a witness that was refused before and one that still is. CI on the new head is green: both Python versions, lint, `corpus-line`, no new warnings.
Found by its builder: `tests/test_batch3.py` can't run as the only file, because `batch3` and `batch5` import each other. Taken into the next ruling.

## What was to fix, one short round on the same branch
CI, both Python versions: 3 failed, 3634 passed. No card changes: `card-status.tsv` must stay byte for byte as it is.
1. `tests/test_oracle_ae.py::test_a_target_named_field_is_still_checked`. Its witness, "{T}: 1 damage to target artifact", is taken at 0.50 (D127), and the engine's checker passes it. Keep the test's point: the same witness refused at stamp 0.49 and taken at 0.50, and one that is still refused at 0.50, for example the same target with `"supertypes": ["Snow"]` (tried).
2. `tests/test_oracle_e1.py::test_token_is_a_triggerSource_and_effectCount_field`. The manifest's list for `token` now ends with `target`. Add it. The comment "never a target field" is out of date: a described target takes `token` from 0.50 (Dogged Hunter); the spell in that test, without a `mode`, stays refused.
3. `tests/test_perchance_batch.py::test_committed_batch_02_paste_file_equals_job_doc_plus_list`. `output/v06/batch-02-paste.txt` still names 0.3.90: write it again with `paste_text` of `tools/perchance_batch.py` from `docs/PERCHANCE_JOB.md` and `batch-02-cards.txt`.
4. **Then run every test file once**, split over four processes (CI needs 14 minutes for it), and only then push. Prepush runs no tests, which is how this got out. Two lines in `HANDOFF.md`; no new report, a section "Repair" in the one that is there.

## The 50 random cards (`random.seed(43)`, names sorted)
Read against the printed text and the rules: **all 50 are compiled right.** So are all 12 "nonblack" ones.

Airship Crash; Anointer of Champions; Ark of Blight; Asphyxiate; Aura Shards; Blisterspit Gremlin; Boggart Loggers; Capashen Unicorn; Carnivorous Moss-Beast; Chandler; Clammy Prowler; Conclave Naturalists; DOT-7 Repair Squad; Daring Demolition; Filigree Sages; Flood; Iconic Shield; Icy Manipulator; Impeccable Timing; Innocence Kami; Iron Hills; Kor Entanglers; Kraul Whipcracker; Ley Druid; Lumengrid Drake; Mirran Spy; Molten Frame; Naturalize; Neck Snap; Nectar Faerie; One-Clown Band; Protective Response; Puncturing Light; Qasali Pridemage; Ravaging Horde; Ravenous Chupacabra; Reclaiming Vines; Righteous Blow; Scorchwalker; Serpent Assassin; Serra Advocate; Staff of Domination; Steelfin Whale; Storm Front; Sunlance; Terashi's Verdict; Tivadar of Thorn; Unbender Tine; Undergrowth Leopard; Volcanic Upheaval.

## Checked
- **Nothing lost or changed:** the 5738 cards of `main` give the same data at the head, and all are supported.
- **473, not 461:** the other 12 come from reading "nonblack", "nonred" and "nonwhite", which the ruling wrongly took as read. It belongs to this slice; the engine's table has the field and the text check knows the word.
- **Played, every new card's targets:** my copy of the engine review's probe, 16 random boards for each of the 473 cards. What may be chosen was worked out from the printed English by code that shares nothing with the compiler: 4946 offers, 26,637 permanents offered and 54,138 not, no difference that is the card's. 608 targets that no longer fitted were left alone.
- **Played, the triggers:** the probe puts "enters" in place of every other trigger, so 160 games of my own cover 138 cards with their real trigger, at the right moment and at a wrong one. All pass. Cases by name: Lumengrid Drake with two and with three artifacts, Krond enchanted and not, Companion of the Trials with and without a Gideon, Vanquish on a blocker.
- `tools/play_shapes.py`: 264 of 264. It crashed on an Adventure's spell; mended.
- **The port** of D127 read line by line against the engine's 43 lines: the same. Checker, manifest and schema are the relayed 0.3.91 files, byte for byte.
- **The changed older test** (`test_removing_any_permissive_entry`) hides no fault: at 0.50 the new table takes over what an older entry stops taking, so the older entry's witness stands at 0.49, where nothing takes over.
- **Ablations:** "nonblack" ignored fails a test by name. Two in `oracle_described.py` fail none of its own tests (the older rules not asked first; the list of states not asked). Both only make our copy of the engine's rules looser, and the checker still stands behind it: carried to the next slice.
- **CI** otherwise: lint and `corpus-line` green, the same files byte for byte, 6 minutes.

## Also found
- `oracle_zone_returns.py` line 195 takes the second effect of a list of one and crashes ("Choose one: ... / Return target creature you control to its owner's hand"). No card reaches it today; the next slice does.

## The next slice
`COMPILER-2027-01-01-return-exile-clue.md`: 188 more cards, tried here, with the engine as it is.

## Cost
about $26: build $9.56, repair $3.17, review about $13 (an estimate: $10 up to the repair). Driver of the repair: no full test run before the push

## Magic scenarios to check
- Royal Assassin aims at a tapped creature, and it is untapped in answer: nothing happens.
- Glass Casket is destroyed before its ability resolves: nothing is exiled.
- Kapsho Kitefins taps something when it enters itself, too.

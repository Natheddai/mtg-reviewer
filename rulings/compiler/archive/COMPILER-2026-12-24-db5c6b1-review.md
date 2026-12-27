# Review: compiler PR 27, C12 on engine 0.3.67 and DSL v0.44 (head `db5c6b1`)
Reviewer: Sonnet. Verdict: **approved**. The first head `cf948b1` failed 14 ablation tests on both Python versions (their "later version" value was still 0.44, the new pin); `db5c6b1` moves those values to 0.45 and changes only tests and the report. CI on the head: test 3.10/3.13, corpus-line, lint all success. Merged `57e3aee`.

Numbers: decks **Dain 70/79, Frodo 70→73/76, Samurai 61→64/73, Vrondiss 66→67/77** (274/305). Corpus **4383→4443**/32502, precon 163→165, own 245→250/280. No supported card lost.

## Checked
- Vendored checker, schema and manifest equal relay 0.3.67. (0.3.68 arrived after the builder started; its v0.44 schema is larger, so C13 pins the newest.)
- All 68 newly non-residue cards compiled and read against Oracle text, the five deck cards included (CR 702.96, 702.34a, 608.2g, 118.9a, 702.45a): none wrong.
- Card scripts for the five pass. 17 of 19 single-detail changes to their JSON made a script fail (the two others: gaps 1 and 2).
- CI limits 20→35 and 25→40 minutes: nothing else in `ci.yml` changed. The `main` run on `8834aa6` was cut off by the old limits.

## The six cards the checker now refuses
Ancient Grudge, Bash to Bits, Ray of Revelation, Fervent Denial, Omnispell Adept, Orc Sureshot. All but Bash to Bits (same shape as Grudge) were played on the pinned engine with temporary scripts and worked, so the compiled cards are right and the refusals are limits of the checker's test setup: a flashback recast with no target, too little mana (Fervent Denial's normal cast, {3}{U}{U}), a tap ability on a creature that just entered (Omnispell Adept), no opposing creature for Orc Sureshot's trigger (603.3d). Not counted, as the ruling says. Ask for the engine: `notes/engine-asks-batch7.md`.
Auron's Inspiration and Ray of Distortion are refused with or without flashback (causes `Position`, `Constraint`), like Trumpet Blast and Disenchant: existing limits.

## Findings, none blocking (in the C13 ruling)
1. Buster Sword: changing "mana value <= damage" to "=" still passes; no script casts a cheaper spell.
2. Prismatic Strands: dropping "creature" from the flashback tap still passes; no script offers a white noncreature permanent.

No Magic reading without an official ruling. Memory limit trial: not run on C12; moved to C13.

# Review: compiler PR 25, C10 re-pin to engine 0.3.60 (head `7a002ab`)
Reviewer: Sonnet. Verdict: **approved**. CI on the head (pull_request run): test 3.10/3.13 (2888 passed, none skipped), corpus-line, lint all success. Merged `2cf6482`.

Numbers: decks **Dain 66→69/79, Frodo 64→65/76, Samurai 57→59/73, Vrondiss 53→57/77** (pass bar met). Corpus **4276→4290**/32502, precon 154→157/652, own 218→228/280.

## Checked
- Vendored checker folder, manifest, schema, README and oracle equal relay `0.3.60/`.
- Card status before and after: none lost; 14 gained (the ten; Armory of Iroas, Brazen Collector, Firemind Vessel, Interplanar Beacon).
- The ten deck cards' compiled JSON and the four others' read against their text. Sphere of Safety drops "or planeswalkers you control": the engine has none, and the compiler refuses the card if the manifest ever lists them.
- Card scripts read against Oracle text and Wizards rulings. Rakish Heir proof reproduced: fails on 0.3.58 (no counter), passes on 0.3.60.
- Ablation: dropping Esper Sentinel's `nth` fails two tests and two card scripts.

## Found in review, fixed before merge (`7a002ab`)
Three script checks could not fail: Duergar Mine-Captain "not while untapped" ran with an empty mana pool; Sword of Hours only doubled 1 counter; Vexing Puzzlebox's counter removal checked "at least 0". No engine or compiler fault.

## Findings, none blocking
1. Balin's trigger is compiled as "a Dwarf you control enters". "Balin or another Dwarf" (603.2) also covers Balin if it is not a Dwarf; the manifest's `selfOrAnother` shape says that. Next compiler slice.

## Carried
Shattered Angel (engine checker, convoke ruling). Modes' four cards wait for a compiler slice on DSL v0.43.

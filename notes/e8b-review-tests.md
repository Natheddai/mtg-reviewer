# E8b review, merge and tests half (engine PR 32, head 88f85e1)
No blocking finding so far.
**Checked**
- Merge bdacd30: the six listed fixes match git's own re-merge; nothing else was changed by hand. Cards, Effects, BatchE7aTests merged cleanly. No test name from either parent is gone; edits to older tests are version literals, two added log readers and one renamed one.
- b87e790 F1 (view reads WardPayment), F2 (casts and uses counted), F5 (tax locked in, both directions, with ablation): done. Reflexive triggers pass `reflexive: true`.
- Pool: `e8b-` added; a slice card with an ability that is never used fails the run.
- 0.39: both schema copies and both oracle copies identical; manifest says 0.3.56 / 0.39; all 138 shape files validate at 0.39.
**Not blocking**
1. The JSON schema accepts Brainstone at 0.38. Not checked whether the loader does (same kind as b87e790 F6).
2. The mutation test still skips most Horn and Gathering Stone mutants ("older gaps").
3. Eight older cards never use their ability in random games: own tests only, no gate. Add decks for them in a later slice.
**Left**
- Test bodies in BatchE8bTests (read by name only); each named refusal in the ruling against a test; capabilities diff; `lookBack` on new triggers; the finisher's CI time note.
- CI run 51368453012: in progress at 15:27Z, started 15:25:49Z, limit 120 min.

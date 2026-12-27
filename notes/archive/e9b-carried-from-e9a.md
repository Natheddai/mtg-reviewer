# For the E9b builder: small additions from the E9a review

**Closed 2026-12-23:** done in E9b (engine PR 34), except the optional T7 cases, which were not done.

Do these after `main` (with E9a) is merged into the E9b branch. None blocks E9a. Delete nothing here; name each as done or not in the report.

**Paste in, all passed at `930f6dc`:** the five tests in `notes/e9a-review-probes.cs.txt` (inside class `BatchE9aTests`; rename `Test_Probe_` to `Test_E9a_`): late arrival and reset, printed cost uses up the first, metalcraft lost, second equip with an ability on the stack, Excalibur and Bruenor. The metalcraft test already covers F4 (Puresteel's equip {0} still resolves below three artifacts, 113.7a).

**Write:**
1. F3: two partner commanders of one player leave the graveyard together as a state-based action (903.9a, 704.3): Cyan triggers once (603.2c).
2. F6 / T7: a real cast of a card from the graveyard (Norika's permission): Cyan triggers (603.6, 601.2a). Also a real cast of Cyan at its reduced cost.
3. T6: with Forge Anew, a sorcery-speed ability that isn't equip stays refused at instant speed.

**Correct:**
4. `INTERPRETATIONS.md` INT-55 names `Test_E9a_FreeFirstEquip_OncePerTurn`, which has both permanents out from the start; point it to the late-arrival test. INT-55 and INT-56: add "agreed by the user, 2026-12-23".

**Watch the random games:** adding E9b's cards regroups the decks. E9a's margins are thin: Puresteel's draw was used once, Excalibur's ability twice, Kíli's free equip twice. If one drops to 0, add copies or lands of its colour; don't lower the check. Rerun the 250 shape-card games and then the suite after the last pool change.

**Optional, if room (T7):** a cancelled or previewed equip leaves the count at 0; {0} instead of an equip cost that isn't mana; a commander sacrificed for mana after choosing Flawless Maneuver's free cost. Skip "{0} plus ward": the ward slice replaces that.

# Engine asks from compiler batch 7 (C7, PR 18, 2026-12-19)
Reviewer-verified from `reports/2026-12-19-batch7.md` in mtg-compiler; the engine builder checks each against its code. Order: precon cards first, then cards finished. Counts: single-blocker / mentions.
1. `cycling {M}.` keyword and cost: precon 10/14, all 96/292. Then `evoke {M}.`: 3/6, 7/25.
2. Chosen target in a triggered effect (`pump`, `grantKeyword`, `addCounters`; "When ~ enters, target creature gets +N/+N"): 92 cards now compiler-unsupported (51 Constraint), 17 single for the ETB pump.
3. `{T}: add {M}.` with a computed amount ("where X is ..."): precon 2/3, all 5/18. Extra land drops ("you may play an additional land"): 2/2, 4/12.
4. Modes ("choose one —", the `modes` card key): precon 8, all 79 ETB mentions. `enchant creature.` (Auras, O-21): precon 14.
5. `morph`, `kicker`, `flashback`, `suspend`, `rebound`, `retrace`, `split second` (precon 3 to 6 each; all: morph 38/141, flashback 37/198).
6. Spell effect lists: `untap` on a target (20 single), `counter` with `draw` (25). Target words "target land", "target artifact or enchantment" (15, 13).
7. `{M}: regenerate ~.` and "can't be regenerated": precon 4, all 59/119. `convoke`, `prowess`, `crew N`, `echo`, `exalted`, `surveil N`, `madness`, `changeling`, `infect` (19 to 34 single each).
8. Multi-face layouts: `split` 123, `modal_dfc` 98, `prepare` 67, `flip` 19.
9. `can't attack or block alone`, `attacks each combat if able`, `can block only creatures with flying` (5, 20, 20).
- From the Play PR 21 review (2026-12-25, engine O-69): Play seed 9757 does not finish (0.3.67 and 0.3.69). Reproduce: `rulings/play/PLAY-2026-12-25-7d5cb80-review.md`, "Slow games".

Carried from C6 (`COMPILER-2026-12-19-6932ea9-review.md`): spell `scry` not implemented, check-card smoke gaps, draw-then-discard hand count, bounce-on-enter probe.

- From the C8a review (2026-12-23): Sachi, Daughter of Seshiro (grantAbility to the checker's affected helper) and Seshiro the Anointed (dealsDamage watcher never placed) still fail the 0.3.53 checker.
- From the C12 review (2026-12-24): the 0.3.67 checker's test setup refuses six cards the engine plays correctly: flashback recast with no target (Ancient Grudge, Bash to Bits, Ray of Revelation), too little mana (Fervent Denial), tap ability while summoning sick (Omnispell Adept), no opposing creature for the trigger (Orc Sureshot). No deck card.
- From the C11 review (2026-12-24, compiler O-34): `destroy` and `moveZone` (exile) on the target word `targetArtifactOrEnchantment` are built only for "destroy up to X". Confirmed on the 0.3.65 checker (cause `Constraint`) with Disenchant and Revoke Existence. 28 cards wait (22 destroy, 6 exile). No deck card is known to.

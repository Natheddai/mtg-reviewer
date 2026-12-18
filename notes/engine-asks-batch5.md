# Engine asks from compiler batch 5 (C5, PR 15, 2026-12-18)

Reviewer-verified from the compiler's report `reports/2026-12-18-batch5.md`; each goes to the next engine ruling that touches the area (E6a-3, E6b or a ride-along). Not yet engine-confirmed: the engine builder checks each against its code.

1. **Destroy-first effect lists fail the checker smoke.** "Destroy target creature. Its controller gains N life / you draw" passes the manifest oracle (`effectLists` lists it) but the checker says "no Destroy resolution in log". Swords to Plowshares (Exile) works; the Destroy family (Swords-style, Beast Within-style) is blocked. Ask: fix the probe or the list, whichever is wrong. CR 701.8a, 608.2c.
2. **No Planeswalker in `cardTypes`.** Selector `types` has Planeswalker since DSL 0.30, `cardTypes` does not. 20 cards ("as long as you control a Jace planeswalker", "enters tapped unless you control a planeswalker") compile and are rejected. Ask: add it (CR 306, 205.2a). Ties to E8 (Ghostly Prison, Norn's Annex).
3. **Old Gnawbone watcher.** "A creature you control deals combat damage to a player" (`dealsDamage`, `that many`) is never placed by the checker probe; same fault as the old Dragonborn Champion. The one checker-fail left in the corpus. CR 510.2, 603.2.
4. **C# `ManifestOracle` lacks the DeclaredSequence exemption** in its effect-list fallback; the compiler's Python port keeps it (Celestial Armor, Genji Glove, Silver Shroud Costume would otherwise read Unimplemented). Ask: make the C# oracle match, so the two agree (R-5).
5. **Keyword filter on watchers** works for `attacks` and `entersBattlefield` only; the manifest doesn't say so (checker message only; Perimeter Captain, Soulcatcher, White Widow). Ask: list it in the manifest (I12) or extend it.
6. **Probe quirk:** a non-legendary Samurai with Bushido 1 fails the Takeno static smoke; the legendary line passes. Low priority.

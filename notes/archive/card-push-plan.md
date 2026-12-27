# Card push plan (2026-12-11; planned vs actual re-run 2026-12-19)

**In plain terms:** the four decks have 220 cards the engine can't play yet. Instead of one small change per card, the engine now builds them in six batches, each a group of related rules features. The table says how many deck cards each batch unlocks. Equipment and keyword grants come first (21 cards, 12 of them Frodo's); triggers that make tokens and counters next (23, 12 of them Dáin's). Dice, which only Vrondiss uses, comes last: none of its 8 dice cards works until other pieces land too.

**Source:** compiler `ade22ee` (engine pin 0.3.35), `output/v06/deck-report.json` and `blocker-triage.json`. Re-run with `tools/card_push_plan.py` from a compiler checkout after each batch. "Unlocked" means every engine gap the compiler's triage labels on that card is in a batch so far; the labels are hand judgement, and a card may still need compiler patterns after the engine ships. Deck counts overlap (a card can be in several decks).

| # | Batch (engine feature group) | Triage gaps | Cards unlocked | By deck | Running total |
|---:|---|---|---:|---|---:|
| 1 | **Equipment and keyword grants** | keywords-new (shroud, protection, can't be blocked…), static-conditional, trigger-grant, granted-abilities, equip-restricted, trigger-attach | 21 | Dain 6, Frodo 12, Samurai 5, Vrondiss 2 | 21 |
| 2 | **Triggers: new events, tokens, counters** | trigger-events, token-in-trigger, trigger-counters, trigger-watcher-filters, trigger-targets, intervening-if | 23 | Dain 12, Frodo 3, Samurai 5, Vrondiss 5 | 44 |
| 3 | **Lands and entering** | entry-other, activate-if-any, mana-restricted, hybrid-mana, choose-on-entry, multi-face | 15 | Dain 8, Frodo 1, Samurai 2, Vrondiss 4 | 59 |
| 4 | **Damage and rules changes** | replacement-damage-rules, rules-effects, damage-targets, attack-restrictions | 15 | Dain 2, Frodo 7, Samurai 4, Vrondiss 3 | 74 |
| 5 | **Amounts and "if you do"** | variable-amounts (engine O-27), may-and-if-you-do (O-31), multi-effect, static-counted, static-subtype-or-filter | 32 | Dain 5, Frodo 9, Samurai 11, Vrondiss 9 | 106 |
| 6 | **Zones, spells, dice** | zone-return, spell-continuous, additional-cost, activated-other-effects, activated-cost-kinds, dice (O-32), destroy-nonCreature, scry-draw-discard | 44 | Dain 7, Frodo 13, Samurai 5, Vrondiss 20 | 150 |

70 cards still need smaller gaps after batch 6 (library-top, search, storied, modal, Auras, sagas, planeswalkers…); re-plan them after batch 4.

**Batch 1 cards:** Akroma's Memorial, Anger, Atarka, Blade of Selves, Brotherhood Regalia, Celestial Armor, Champion's Helm, Commander's Plate, Dúnedain Blade, Hand of Honor, Hero's Heirloom, Konda's Hatamoto, Lightning Greaves, Mirror Shield, Nagao, Quick-Draw Katana, Silver Shroud Costume, The Reaver Cleaver, Trailblazer's Boots, Whispersilk Cloak, Wrench.
**Batch 2 cards:** Cathars' Crusade, Colossal Majesty, Dragonmaster Outcast, Dwalin, Dwarven Mine, Eiganjo Exemplar, Electrostatic Infantry, Erebor Flamesmith, Garruk's Uprising, Gimli of the Glittering Caves, Gimli Counter of Kills, Gold Pan, Goldvein Pick, Indebted Samurai, Reyav, Seven-Tail Mentor, Sram, Tarrian's Soulcleaver, Thorin Company's Leader, Thorin Mountain-king, Thunderbreak Regent, Warchanter Skald, Wrathful Red Dragon.

**Each feature is built as the general rule** (STATUS goal paragraph), not shaped to one card: e.g. batch 1 is "grant any keyword or quoted ability while/when …", not "Lightning Greaves". Protection (702.16) is in batch 1 and is commit-path enough to need its walkthrough first. Within a batch, Vrondiss combo pieces go first among its cards (earlier milestone-3 order).

## Planned vs actual (re-run 2026-12-19, compiler `32e978b`, engine pin 0.3.46)
`tools/card_push_plan.py` on `32e978b` now lists only what is still blocked (its per-batch rows count cards still waiting, not cards built). Planned counts are from the plan at the go (compiler `cfe9a2f`; the 2026-12-11 table above is older). Actual is the compiler's own count of cards each batch made fully supported; batches 4 and 5 are from the user's audit (2026-12-19), and the script's list for batch 5 shows 6 of 32 passing in `card-status.tsv` (it counts names, the audit counts the batch's finished cards).

| Batch | Planned | Done | Share |
|---|---:|---:|---:|
| 1–3 | 59 | built (batch 2's Thorin Mountain-king and batch 3's Lorehold Archivist moved to later batches) | n/a |
| 4 Damage and rules changes | 19 | 14 | 74% |
| 5 Amounts and "if you do" | 32 | 10 | 31% |
| 6 Zones, spells, dice | 44 | 0 so far (E6a parts 1–2 merged, E6a-3 building) | not yet |

Still blocked now: 141 distinct deck cards; the script's open buckets are Amounts (26 cards), Zones/spells/dice (44) and 70 not yet in any batch. Reading: a batch delivers about 12 cards at the recent yield, not its plan.

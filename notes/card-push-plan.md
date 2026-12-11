# Card push plan (2026-12-11)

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

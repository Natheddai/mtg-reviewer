# Universal build order: which general mechanics unlock the most cards

Reviewer, 2026-11-27. **Method:** every Commander-legal paper card in Scryfall's Oracle bulk (2026-11-27: 31,597 cards) was matched by name to its Forge card script (29,525 matched). Each script was reduced to the general building blocks it names: effect types, trigger types, static types, replacement types, keywords (zone moves split by from→to). Forge's glue and bookkeeping (`Cleanup`, `StoreSVar`, `Branch`, `Repeat`, `RepeatEach`, `ChangeZoneResolve`) are excluded, and Forge's "as this enters" static triggers (80 cards) are counted as replacements, as the rules treat them (revised after reading Forge's scripting docs). Then greedy order: each step adds the block that completes the most cards whose every block is already in the set.
**Licence:** Forge is GPL-3.0. Its files are not in any of our repos and never will be; this note holds only aggregate counts and block names (facts about card frequency). Our authority stays the CR and Wizards' rulings.
**Caveats:** Forge's blocks are coarse (`Pump` and `Continuous` each cover many variants), so "has the block" ≠ "runs every card with it": the percentages are **upper bounds**. The order reflects Forge's decomposition, which is a good frequency proxy, not a rules authority. 322 cards need no block at all (vanilla).

| # | Block (Forge name) | What it is | + cards | Cumulative | % of 31,597 |
|---:|---|---|---:|---:|---:|
| 1 | `effect:Pump` | +N/+N (or keywords) until end of turn, targeted | 706 | 1028 | 3.3% |
| 2 | `static:Continuous` | static effects: anthems, "equipped creature gets", keyword grants, type changes | 602 | 1630 | 5.2% |
| 3 | `effect:DealDamage` | deal damage | 440 | 2070 | 6.6% |
| 4 | `effect:Mana` | add mana | 398 | 2468 | 7.8% |
| 5 | `effect:Destroy` | destroy | 285 | 2753 | 8.7% |
| 6 | `effect:Token` | create tokens (any token, not only predefined) | 303 | 3056 | 9.7% |
| 7 | `trigger:ChangesZone` | enters / dies / leaves triggers | 491 | 3547 | 11.2% |
| 8 | `effect:Draw` | draw cards | 444 | 3991 | 12.6% |
| 9 | `keyword:Flying` | flying | 401 | 4392 | 13.9% |
| 10 | `effect:PutCounter` | put counters on | 429 | 4821 | 15.3% |
| 11 | `effect:GainLife` | gain life | 386 | 5207 | 16.5% |
| 12 | `keyword:Enchant` | Auras (enchant) | 370 | 5577 | 17.7% |
| 13 | `trigger:Phase` | "at the beginning of [step]" triggers | 335 | 5912 | 18.7% |
| 14 | `effect:Discard` | discard | 309 | 6221 | 19.7% |
| 15 | `trigger:SpellCast` | "whenever you cast" triggers | 300 | 6521 | 20.6% |
| 16 | `effect:LoseLife` | lose life | 305 | 6826 | 21.6% |
| 17 | `effect:PumpAll` | mass +N/+N or keywords until end of turn | 304 | 7130 | 22.6% |
| 18 | `trigger:Attacks` | "whenever … attacks" triggers | 298 | 7428 | 23.5% |
| 19 | `effect:Effect` | temporary rules effects ("this turn, …"), emblems | 292 | 7720 | 24.4% |
| 20 | `effect:Dig` | look at the top N, take some | 286 | 8006 | 25.3% |
| 21 | `effect:ChangeZone[Battlefield->Hand]` | bounce to hand | 260 | 8266 | 26.2% |
| 22 | `effect:ChangeZone[Graveyard->Hand]` | return from graveyard to hand | 253 | 8519 | 27.0% |
| 23 | `effect:Animate` | becomes a creature / gains types until … | 258 | 8777 | 27.8% |
| 24 | `keyword:Trample` | trample | 241 | 9018 | 28.5% |
| 25 | `effect:Sacrifice` | sacrifice (as an effect) | 233 | 9251 | 29.3% |
| 26 | `effect:ChangeZone[Graveyard->Battlefield]` | reanimate | 238 | 9489 | 30.0% |
| 27 | `effect:Tap` | tap target | 239 | 9728 | 30.8% |
| 28 | `replace:Moved` | zone-change replacements ("exile it instead", enters tapped, …) | 449 | 10177 | 32.2% |
| 29 | `effect:Charm` | modal "choose one —" | 241 | 10418 | 33.0% |
| 30 | `effect:Counter` | counter target spell | 250 | 10668 | 33.8% |
| 31 | `effect:ChangeZone[Library->Battlefield]` | search to battlefield | 230 | 10898 | 34.5% |
| 32 | `keyword:Equip` | equip | 227 | 11125 | 35.2% |
| 33 | `trigger:DamageDone` | "whenever … deals damage" triggers | 226 | 11351 | 35.9% |
| 34 | `effect:Scry` | scry | 224 | 11575 | 36.6% |
| 35 | `keyword:Vigilance` | vigilance | 224 | 11799 | 37.3% |
| 36 | `static:ReduceCost` | cost reductions | 226 | 12025 | 38.1% |
| 37 | `keyword:Flash` | flash | 224 | 12249 | 38.8% |
| 38 | `effect:Mill` | mill | 223 | 12472 | 39.5% |
| 39 | `effect:ChangeZone[Battlefield->Exile]` | exile target permanent | 220 | 12692 | 40.2% |
| 40 | `keyword:Haste` | haste | 219 | 12911 | 40.9% |
| 41 | `effect:Untap` | untap | 218 | 13129 | 41.6% |
| 42 | `effect:ChangeZone[Library->Hand]` | search to hand (tutors) | 218 | 13347 | 42.2% |
| 43 | `keyword:Etbcounter` | enters with counters | 201 | 13548 | 42.9% |
| 44 | `static:CantBlockBy` | evasion: "can't be blocked by …" | 196 | 13744 | 43.5% |
| 45 | `effect:DamageAll` | damage to each … | 189 | 13933 | 44.1% |
| 46 | `keyword:Reach` | reach | 172 | 14105 | 44.6% |
| 47 | `effect:Regenerate` | regenerate | 168 | 14273 | 45.2% |
| 48 | `effect:DestroyAll` | destroy all … (wraths) | 161 | 14434 | 45.7% |
| 49 | `keyword:Cycling` | cycling | 164 | 14598 | 46.2% |
| 50 | `keyword:Kicker` | kicker | 159 | 14757 | 46.7% |
| 51 | `keyword:Defender` | defender | 153 | 14910 | 47.2% |
| 52 | `keyword:First` | first strike | 155 | 15065 | 47.7% |
| 53 | `keyword:Flashback` | flashback | 144 | 15209 | 48.1% |
| 54 | `effect:GainControl` | gain control | 143 | 15352 | 48.6% |
| 55 | `keyword:Lifelink` | lifelink | 143 | 15495 | 49.0% |
| 56 | `keyword:Deathtouch` | deathtouch | 156 | 15651 | 49.5% |
| 57 | `keyword:Menace` | menace | 150 | 15801 | 50.0% |
| 58 | `effect:ChangeZone[Graveyard->Exile]` | exile from graveyard | 148 | 15949 | 50.5% |
| 59 | `effect:CopyPermanent` | token copy of a permanent | 150 | 16099 | 51.0% |
| 60 | `effect:Attach` | attach (Auras/Equipment by effect) | 137 | 16236 | 51.4% |

## Generality checklist (ideas from Forge's scripting docs; the rules decide, not Forge)
Every new effect, trigger, static or cost should be general along these dimensions. A review asks for each:
- **Who or what is affected:** a target (with a selector), or a non-targeted set ("each creature your opponents control", "you", "each opponent", "the enchanted creature").
- **The selector:** composable from types, subtypes, supertypes, color, controller/owner, tapped/untapped, token/nontoken, "other", "with [keyword]", attacking/blocking, numeric comparisons (power, toughness, mana value, counters), and their negations, combined with and/or.
- **Duration:** until end of turn, until end of combat, until your next turn, as long as you control [source], as long as [source] is on the battlefield, indefinitely.
- **When a condition is checked:** when cast or activated (a restriction: timing, once per turn, from which zone, "only if you control…"), or on resolution (a condition: "if…, then…").
- **Costs as parts:** mana, tap/untap, pay life, sacrifice (self or a selector), discard, exile (from hand, graveyard or library top), remove counters, return to hand.
- **Amounts:** a number, X, or "for each [selector]".
- **Triggers:** the event plus selectors on each object involved (source, target, player), and "one or more" batching.

## Where Forge departs from the rules (don't imitate)
- Its default duration is "until end of turn" by convention; the rules default is indefinite (611.2a).
- It scripts "as this enters" effects as stack-skipping triggers; the rules make them replacements (614.1c–d, 614.12).
- Some "plaintext keywords" are hard-coded text, not rules objects.
- It implements copy effects only as resolving effects, not as layer 1 (613.2a).

The engine already follows the rules on all four.

**How to use it:** this is the universal order for engine work; the three decks are the yardstick and the tie-breaker. Before ruling a slice, the reviewer checks the next unsupported blocks here against what the engine already declares. Each block must be built in its general form (see STATUS, generality check). Next step: the engine maps each block name above to its own vocabulary (supported / partial / missing), from these names alone, never from Forge's files.

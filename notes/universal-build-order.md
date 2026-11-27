# Universal build order: which general mechanics unlock the most cards

Reviewer, 2026-11-27. **Method:** every Commander-legal paper card in Scryfall's Oracle bulk (2026-11-27: 31,597 cards) was matched by name to its Forge card script (29,525 matched). Each script was reduced to the general building blocks it names: effect types, trigger types, static types, replacement types, keywords (zone moves split by from→to). Forge's internal bookkeeping (`Cleanup`) is excluded. Then greedy order: each step adds the block that completes the most cards whose every block is already in the set.
**Licence:** Forge is GPL-3.0. Its files are not in any of our repos and never will be; this note holds only aggregate counts and block names (facts about card frequency). Our authority stays the CR and Wizards' rulings.
**Caveats:** Forge's blocks are coarse (`Pump` and `Continuous` each cover many variants), so "has the block" ≠ "runs every card with it": the percentages are **upper bounds**. The order reflects Forge's decomposition, which is a good frequency proxy, not a rules authority. 322 cards need no block at all (vanilla).

| # | Block (Forge name) | What it is | + cards | Cumulative | % of 31,597 |
|---:|---|---|---:|---:|---:|
| 1 | `effect:Pump` | +N/+N (or keywords) until end of turn, targeted | 704 | 1026 | 3.2% |
| 2 | `static:Continuous` | static effects: anthems, "equipped creature gets", keyword grants, type changes | 602 | 1628 | 5.2% |
| 3 | `effect:DealDamage` | deal damage | 434 | 2062 | 6.5% |
| 4 | `effect:Mana` | add mana | 398 | 2460 | 7.8% |
| 5 | `effect:Destroy` | destroy | 283 | 2743 | 8.7% |
| 6 | `effect:Draw` | draw cards | 300 | 3043 | 9.6% |
| 7 | `trigger:ChangesZone` | enters / dies / leaves triggers | 375 | 3418 | 10.8% |
| 8 | `effect:Token` | create tokens (any token, not only predefined) | 548 | 3966 | 12.6% |
| 9 | `keyword:Flying` | flying | 400 | 4366 | 13.8% |
| 10 | `effect:PutCounter` | put counters on | 424 | 4790 | 15.2% |
| 11 | `effect:GainLife` | gain life | 384 | 5174 | 16.4% |
| 12 | `keyword:Enchant` | Auras (enchant) | 370 | 5544 | 17.5% |
| 13 | `trigger:Phase` | "at the beginning of [step]" triggers | 331 | 5875 | 18.6% |
| 14 | `effect:Discard` | discard | 304 | 6179 | 19.6% |
| 15 | `trigger:SpellCast` | "whenever you cast" triggers | 300 | 6479 | 20.5% |
| 16 | `effect:LoseLife` | lose life | 299 | 6778 | 21.5% |
| 17 | `effect:PumpAll` | mass +N/+N or keywords until end of turn | 302 | 7080 | 22.4% |
| 18 | `trigger:Attacks` | "whenever … attacks" triggers | 297 | 7377 | 23.3% |
| 19 | `effect:Effect` | temporary rules effects ("this turn, …"), emblems | 289 | 7666 | 24.3% |
| 20 | `effect:Dig` | look at the top N, take some | 280 | 7946 | 25.1% |
| 21 | `effect:ChangeZone[Battlefield->Hand]` | bounce to hand | 259 | 8205 | 26.0% |
| 22 | `effect:ChangeZone[Graveyard->Hand]` | return from graveyard to hand | 253 | 8458 | 26.8% |
| 23 | `effect:Animate` | becomes a creature / gains types until … | 258 | 8716 | 27.6% |
| 24 | `keyword:Trample` | trample | 241 | 8957 | 28.3% |
| 25 | `effect:Tap` | tap target | 233 | 9190 | 29.1% |
| 26 | `replace:Moved` | zone-change replacements ("exile it instead", enters tapped, …) | 424 | 9614 | 30.4% |
| 27 | `effect:Sacrifice` | sacrifice (as an effect) | 249 | 9863 | 31.2% |
| 28 | `effect:ChangeZone[Graveyard->Battlefield]` | reanimate | 245 | 10108 | 32.0% |
| 29 | `effect:Charm` | modal "choose one —" | 241 | 10349 | 32.8% |
| 30 | `effect:Counter` | counter target spell | 248 | 10597 | 33.5% |
| 31 | `effect:ChangeZone[Library->Battlefield]` | search to battlefield | 228 | 10825 | 34.3% |
| 32 | `keyword:Equip` | equip | 226 | 11051 | 35.0% |
| 33 | `trigger:DamageDone` | "whenever … deals damage" triggers | 224 | 11275 | 35.7% |
| 34 | `effect:Scry` | scry | 223 | 11498 | 36.4% |
| 35 | `keyword:Vigilance` | vigilance | 224 | 11722 | 37.1% |
| 36 | `static:ReduceCost` | cost reductions | 225 | 11947 | 37.8% |
| 37 | `keyword:Flash` | flash | 223 | 12170 | 38.5% |
| 38 | `effect:ChangeZone[Battlefield->Exile]` | exile target permanent | 221 | 12391 | 39.2% |
| 39 | `effect:Mill` | mill | 222 | 12613 | 39.9% |
| 40 | `effect:Untap` | untap | 218 | 12831 | 40.6% |
| 41 | `keyword:Haste` | haste | 218 | 13049 | 41.3% |
| 42 | `effect:ChangeZone[Library->Hand]` | search to hand (tutors) | 218 | 13267 | 42.0% |
| 43 | `keyword:Etbcounter` | enters with counters | 201 | 13468 | 42.6% |
| 44 | `static:CantBlockBy` | evasion: "can't be blocked by …" | 195 | 13663 | 43.2% |
| 45 | `effect:DamageAll` | damage to each … | 184 | 13847 | 43.8% |
| 46 | `keyword:Reach` | reach | 172 | 14019 | 44.4% |
| 47 | `effect:Regenerate` | regenerate | 168 | 14187 | 44.9% |
| 48 | `keyword:Cycling` | cycling | 160 | 14347 | 45.4% |
| 49 | `keyword:Kicker` | kicker | 157 | 14504 | 45.9% |
| 50 | `effect:DestroyAll` | destroy all … (wraths) | 157 | 14661 | 46.4% |
| 51 | `keyword:Defender` | defender | 154 | 14815 | 46.9% |
| 52 | `keyword:First` | first strike | 156 | 14971 | 47.4% |
| 53 | `keyword:Flashback` | flashback | 144 | 15115 | 47.8% |
| 54 | `effect:ChangeZone[Graveyard->Exile]` | exile from graveyard | 145 | 15260 | 48.3% |
| 55 | `keyword:Menace` | menace | 143 | 15403 | 48.7% |
| 56 | `keyword:Deathtouch` | deathtouch | 147 | 15550 | 49.2% |
| 57 | `keyword:Lifelink` | lifelink | 161 | 15711 | 49.7% |
| 58 | `effect:GainControl` | gain control | 144 | 15855 | 50.2% |
| 59 | `effect:CopyPermanent` | token copy of a permanent | 143 | 15998 | 50.6% |
| 60 | `effect:Attach` | attach (Auras/Equipment by effect) | 133 | 16131 | 51.1% |

**How to use it:** this is the universal order for engine work; the three decks are the yardstick and the tie-breaker. Before ruling a slice, the reviewer checks the next unsupported blocks here against what the engine already declares. Each block must be built in its general form (see STATUS, generality check). Next step: the engine maps each block name above to its own vocabulary (supported / partial / missing), from these names alone, never from Forge's files.

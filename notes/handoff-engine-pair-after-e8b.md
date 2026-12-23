# Hand-off: rulings for the engine pair after E8b (2026-12-23, not finished)

Stopped at the 150k context cap. **No ruling is written yet.** Everything under "Proposed" is a reading of card text, not probed on a checker and not checked against the CR file.

## Established
- Input: compiler `6a16863` `output/v06/deck-report.json` (111 distinct deck cards unsupported), minus the 37 cards of E7a, E7b, E8a and E8b (`milestone-3-plan.md` "Regrouped 2026-12-23"). **74 distinct cards remain if all 37 land**; their labels and Oracle text are at the end of this file.
- E8b branch `claude/project-thread-c56r7x` at `a1c3870`: Dawn of Hope done; Ancestral Katana, Brainstone and the finish are left. E8a branch `claude/project-thread-d5whxp` at `5d533f4`: all nine coded.

## Proposed pair (probe first)
- **First builder, E9a: equip and casting costs.** Kíli the Resourceful, Bruenor Battlehammer, Forge Anew (O-54), Puresteel Paladin, Flawless Maneuver, Cyan; Excalibur if room. Casting and activation steps: Opus/Opus, walkthrough first. Kíli needs E8a's storied; Bruenor's bonus may use E7b's `attachedTo`.
- **Second builder, E9b: triggers, targets and mass effects, no casting, layers or replacement.** Candidates: Ori, Auron, Hammers of Moradin, Michiko Konda, Oathkeeper, Karn's Bastion (proliferate). Taurean Mauler's changeling is a layer 4 ability that defines a characteristic, so leave it out unless changeling already exists. Opus if new schema shapes are needed. Carry the E7b review's F2 (named counters from abilities and spells; "lose [keyword]" on one target).
- **Not beside E9a: modes** (Umezawa's Jitte, Return to Nature). Modes are chosen while casting or activating, the same steps E9a changes. They fit the slice after.

## Left to do
1. Probe the candidates with `check-card`, on E8b's branch and E8a's branch (build: `dotnet build src/MtgEngine.Tests -c Release -o <dir>`; .NET must be installed first). Move cards by what the refusals say. Don't read whole engine files or whole older rulings.
2. Write both rulings in the form of the E8a and E8b rulings, with CR numbers read from the CR file. Both must say: **starts only after Play P6 has merged** (E7b and C8a already have); order is P6, E8a, E8b, C8b first; second builder leaves E8a's list of shared files alone; no new Opus slice here after 2026-12-24 04:00 UTC.
3. `REVIEWER_STATUS.md`, "Fast run" section (budget 1900): the user, 2026-12-23 08:03 UTC: finish before starting; order E7b, C8a, P6, then E8a, E8b, C8b; no other new slice until E7b, C8a and P6 have merged; **context cap 300k for engine builders, 150k for everyone else, no fallback to 150k**; open slices resume by themselves when the 5-hour limit lifts. Replace "150k context cap" there. Point "Next 3 slices" at the new rulings.
4. The 06:02 UTC usage reading is already added to `slice-costs.md` on this branch. Rebase on `main`, run `state_budget.py`, delete this file, open the PR, merge when CI is green.

## The 74 cards (D/F/S/V = Dain, Frodo, Samurai, Vrondiss; labels are hand-made and coarse)
## All That Glitters [F] ['static-counted', 'aura'] {1}{W} Enchantment — Aura
Enchant creature / Enchanted creature gets +1/+1 for each artifact and/or enchantment you control.
## Arena of Glory [D] ['activated-cost-kinds', 'trigger-grant', 'mana-restricted']  Land
This land enters tapped unless you control a Mountain. / {T}: Add {R}. / {R}, {T}, Exert this land: Add {R}{R}. If any of that mana is spent on a creature spell, it gains haste until end of turn. (An exerted permanent won't untap during your next untap step.)
## Auron, Venerated Guardian [S] ['variable-amounts', 'trigger-targets', 'zone-return'] {3}{W} Legendary Creature — Human Spirit Samurai
Vigilance / Shooting Star — Whenever Auron attacks, put a +1/+1 counter on it. When you do, exile target creature defending player controls with power less than Auron's power until Auron leaves the battlefield.
## Balin, Loremaster [D] ['scry-draw-discard', 'variable-amounts', 'may-and-if-you-do', 'trigger-watcher-filters', 'storied'] {3}{R}{R} Legendary Creature — Dwarf Bard
Storied (If you control three or more artifacts, legendaries, and/or Sagas, you have an enduring story for the rest of the game.) / Whenever Balin or another Dwarf you control enters, you may discard your hand. Draw X cards, where X is the number of cards discarded this way. If you have an enduring story, Balin deals X damage to each opponent.
## Banishing Slash [S] ['token-activated-or-spell', 'destroy-nonCreature', 'multi-effect', 'effect-condition'] {W}{W} Sorcery
Destroy up to one target artifact, enchantment, or tapped creature. Then if you control an artifact and an enchantment, create a 2/2 white Samurai creature token with vigilance.
## Banner of Kinship [S] ['variable-amounts', 'choose-on-entry', 'static-subtype-or-filter', 'static-counted', 'entry-other'] {5} Artifact
As this artifact enters, choose a creature type. This artifact enters with a fellowship counter on it for each creature you control of the chosen type. / Creatures you control of the chosen type get +1/+1 for each fellowship counter on this artifact.
## Barbarian Class [V] ['activated-other-effects', 'trigger-events', 'keywords-new', 'dice', 'trigger-grant', 'class-levels'] {R} Enchantment — Class
(Gain the next level as a sorcery to add its ability.) / If you would roll one or more dice, instead roll that many dice plus one and ignore the lowest roll. / {1}{R}: Level 2 / Whenever you roll one or more dice, target creature you control gets +2/+0 and gains menace until end of turn. / {2}{R}: Level 3 / Creatures you control have haste.
## Bruenor Battlehammer [D] ['static-subtype-or-filter', 'cost-modifiers', 'static-counted'] {2}{R}{W} Legendary Creature — Dwarf Warrior
Each creature you control gets +2/+0 for each Equipment attached to it. / You may pay {0} rather than pay the equip cost of the first equip ability you activate each turn.
## Buster Sword [FS] ['may-and-if-you-do', 'cost-modifiers', 'multi-effect'] {3} Artifact — Equipment
Equipped creature gets +3/+2. / Whenever equipped creature deals combat damage to a player, draw a card, then you may cast a spell from your hand with mana value less than or equal to that damage without paying its mana cost. / Equip {2}
## Cadric, Soul Kindler [D] ['token-activated-or-spell', 'may-and-if-you-do', 'rules-effects', 'trigger-grant', 'zone-return', 'token-rich'] {2}{R}{W} Legendary Creature — Dwarf Wizard
The "legend rule" doesn't apply to tokens you control. / Whenever another nontoken legendary permanent you control enters, you may pay {1}. If you do, create a token that's a copy of it. That token gains haste. Sacrifice it at the beginning of the next end step.
## Cathedral of Serra [D] ['static-subtype-or-filter', 'granted-abilities']  Land
White legendary creatures you control have "bands with other legendary creatures." (Any legendary creatures can attack in a band as long as at least one has "bands with other legendary creatures." Bands are blocked as a group. If at least two legendary creatures you control, one of which has "bands with other legendary creatures," are blocking or being blocked by the same creature, you divide that creature's combat damage, not its controller, among any of the creatures it's being blocked by or is blocking.)
## Chaos Dragon [V] ['trigger-events', 'attack-restrictions', 'dice'] {1}{R}{R} Creature — Dragon
Flying, haste / This creature attacks each combat if able. / At the beginning of combat on your turn, each player rolls a d20. If one or more opponents had the highest result, this creature can't attack those players or planeswalkers they control this combat.
## Component Pouch [V] ['activated-cost-kinds', 'dice'] {3} Artifact
{T}, Remove a component counter from this artifact: Add two mana of different colors. / {T}: Roll a d20. / 1—9 | Put a component counter on this artifact. / 10—20 | Put two component counters on this artifact.
## Cori Mountain Monastery [D] ['activated-other-effects', 'library-top']  Land
This land enters tapped unless you control a Plains or an Island. / {T}: Add {R}. / {3}{R}, {T}: Exile the top card of your library. Until the end of your next turn, you may play that card.
## Crown of Gondor [S] ['cost-modifiers', 'intervening-if', 'monarch'] {3} Legendary Artifact — Equipment
Equipped creature gets +1/+1 for each creature you control. / When a legendary creature you control enters, if there is no monarch, you become the monarch. / Equip {4}. This ability costs {3} less to activate if you're the monarch.
## Crucible of the Spirit Dragon [V] ['counters-targets', 'variable-amounts', 'activated-cost-kinds', 'mana-restricted']  Land
{T}: Add {C}. / {1}, {T}: Put a storage counter on this land. / {T}, Remove X storage counters from this land: Add X mana in any combination of colors. Spend this mana only to cast Dragon spells or activate abilities of Dragons.
## Cyan, Vengeful Samurai [S] ['trigger-events', 'cost-modifiers', 'trigger-counters'] {6}{W} Legendary Creature — Human Samurai
This spell costs {1} less to cast for each creature card in your graveyard. / Double strike / Whenever one or more creature cards leave your graveyard, put a +1/+1 counter on Cyan.
## Dawn's Truce [F] ['additional-cost', 'spell-continuous', 'effect-condition'] {1}{W} Instant
Gift a card (You may promise an opponent a gift as you cast this spell. If you do, they draw a card before its other effects.) / You and permanents you control gain hexproof until end of turn. If the gift was promised, permanents you control also gain indestructible until end of turn.
## Depala, Pilot Exemplar [D] ['trigger-events', 'may-and-if-you-do', 'static-subtype-or-filter', 'library-top', 'static-conditional'] {1}{R}{W} Legendary Creature — Dwarf Pilot
Other Dwarves you control get +1/+1. / Each Vehicle you control gets +1/+1 as long as it's a creature. / Whenever Depala becomes tapped, you may pay {X}. If you do, reveal the top X cards of your library, put all Dwarf and Vehicle cards from among them into your hand, then put the rest on the bottom of your library in a random order.
## Dragonhawk, Fate's Tempest [V] ['variable-amounts', 'trigger-watcher-filters', 'library-top'] {3}{R}{R} Legendary Creature — Bird Dragon
Flying / Whenever Dragonhawk enters or attacks, exile the top X cards of your library, where X is the number of creatures you control with power 4 or greater. You may play those cards until your next end step. At the beginning of your next end step, Dragonhawk deals 2 damage to each opponent for each of those cards that are still exiled.
## Druid of Purification [V] ['choose-on-entry', 'destroy-nonCreature'] {3}{G} Creature — Human Druid
When this creature enters, starting with you, each player may choose an artifact or enchantment you don't control. Destroy each permanent chosen this way.
## Duergar Mine-Captain [D] ['activated-cost-kinds', 'hybrid-mana'] {2}{R/W} Creature — Dwarf Soldier
{1}{R/W}, {Q}: Attacking creatures get +1/+0 until end of turn. ({Q} is the untap symbol.)
## Dwarven Vigilantes [D] ['may-and-if-you-do', 'trigger-targets', 'attack-restrictions'] {2}{R} Creature — Dwarf
Whenever this creature attacks and isn't blocked, you may have it deal damage equal to its power to target creature. If you do, this creature assigns no combat damage this turn.
## Esper Sentinel [S] ['variable-amounts', 'trigger-events', 'unless-pays'] {W} Artifact Creature — Human Soldier
Whenever an opponent casts their first noncreature spell each turn, draw a card unless that player pays {X}, where X is this creature's power.
## Ethereal Armor [F] ['static-counted', 'aura'] {W} Enchantment — Aura
Enchant creature / Enchanted creature gets +1/+1 for each enchantment you control and has first strike.
## Excalibur, Sword of Eden [D] ['variable-amounts', 'cost-modifiers'] {12} Legendary Artifact — Equipment
This spell costs {X} less to cast, where X is the total mana value of historic permanents you control. (Artifacts, legendaries, and Sagas are historic.) / Equipped creature gets +10/+0 and has vigilance. / Equip legendary creature {2}
## Flawless Maneuver [F] ['additional-cost'] {2}{W} Instant
If you control a commander, you may cast this spell without paying its mana cost. / Creatures you control gain indestructible until end of turn.
## Forge Anew [F] ['rules-effects', 'cost-modifiers'] {2}{W} Enchantment
When this enchantment enters, return target Equipment card from your graveyard to the battlefield. / During your turn, you may activate equip abilities any time you could cast an instant. / You may pay {0} rather than pay the equip cost of the first equip ability you activate during each of your turns.
## Glóin, Dwarf Emissary [D] ['activated-other-effects', 'trigger-events', 'activated-cost-kinds', 'token-in-trigger', 'once-per-turn-trigger'] {2}{R} Legendary Creature — Dwarf Advisor
Whenever you cast a historic spell, create a Treasure token. This ability triggers only once each turn. (Artifacts, legendaries, and Sagas are historic.) / {T}, Sacrifice a Treasure: Goad target creature. (Until your next turn, that creature attacks each combat if able and attacks a player other than you if able.)
## Green Sun's Twilight [V] ['variable-amounts', 'library-top'] {X}{G} Sorcery
Reveal the top X plus one cards of your library. Choose a creature card and/or a land card from among them. Put those cards into your hand and the rest on the bottom of your library in a random order. If X is 5 or more, instead put the chosen cards onto the battlefield or into your hand and the rest on the bottom of your library in a random order.
## Hammers of Moradin [D] ['trigger-targets', 'keywords-new', 'tap-untap'] {2}{W} Creature — Dwarf Cleric
Myriad (Whenever this creature attacks, for each opponent other than defending player, you may create a token copy that's tapped and attacking that player or a planeswalker they control. Exile the tokens at end of combat.) / Whenever this creature attacks, for each opponent, tap up to one target creature that player controls.
## Helm of the Host [DF] ['trigger-events', 'trigger-grant', 'token-rich'] {4} Legendary Artifact — Equipment
At the beginning of combat on your turn, create a token that's a copy of equipped creature, except the token isn't legendary. That token gains haste. / Equip {5}
## Karn's Bastion [S] ['activated-other-effects']  Land
{T}: Add {C}. / {4}, {T}: Proliferate. (Choose any number of permanents and/or players, then give each another counter of each kind already there.)
## Kentaro, the Smiling Cat [S] ['variable-amounts', 'cost-modifiers'] {1}{W} Legendary Creature — Human Samurai
Bushido 1 (Whenever this creature blocks or becomes blocked, it gets +1/+1 until end of turn.) / You may pay {X} rather than pay the mana cost for Samurai spells you cast, where X is that spell's mana value.
## Klauth's Will [V] ['variable-amounts', 'choose-on-entry', 'destroy-nonCreature', 'modal', 'damage-targets'] {X}{R}{R}{G} Instant
Choose one. If you control a commander as you cast this spell, you may choose both instead. / • Breathe Flame — Klauth's Will deals X damage to each creature without flying. / • Smash Relics — Destroy up to X target artifacts and/or enchantments.
## Klauth, Unrivaled Ancient [V] ['variable-amounts', 'trigger-grant', 'mana-restricted', 'mana-trigger'] {5}{R}{G} Legendary Creature — Dragon
Flying, haste / Whenever Klauth attacks, add X mana in any combination of colors, where X is the total power of attacking creatures. Spend this mana only to cast spells. Until end of turn, you don't lose this mana as steps and phases end.
## Konda's Banner [S] ['shares-type-or-color', 'equip-restricted'] {2} Legendary Artifact — Equipment
Konda's Banner can be attached only to a legendary creature. / Creatures that share a color with equipped creature get +1/+1. / Creatures that share a creature type with equipped creature get +1/+1. / Equip {2}
## Kíli the Resourceful [D] ['cost-modifiers', 'storied', 'once-per-turn-trigger'] {1}{W} Legendary Creature — Dwarf Scout
Storied (If you control three or more artifacts, legendaries, and/or Sagas, you have an enduring story for the rest of the game.) / As long as you have an enduring story, you may pay {0} rather than pay the equip cost of the first equip ability you activate each turn. / Whenever another Dwarf or Equipment you control enters, draw a card. This ability triggers only once each turn.
## Leonardo, Sewer Samurai [S] ['additional-cost', 'rules-effects', 'entry-other'] {3}{W} Legendary Creature — Mutant Ninja Turtle Samurai
Sneak {2}{W}{W} / Double strike / During your turn, you may cast creature spells with power or toughness 1 or less from your graveyard. If you cast a spell this way, that creature enters with a finality counter on it. (If a creature with a finality counter on it would die, exile it instead.)
## Lorehold Archivist // Restore Relic [D] ['multi-face'] {1}{R}{W} Creature — Dwarf Artificer
First strike / At the beginning of your upkeep, if there are three or more artifact and/or creature cards in your graveyard, this creature becomes prepared. (While it's prepared, you may cast a copy of its spell. Doing so unprepares it.) // Exile target artifact or creature card from your graveyard. Create a token that's a copy of it.
## Magmaquake [V] ['variable-amounts', 'damage-targets'] {X}{R}{R} Instant
Magmaquake deals X damage to each creature without flying and each planeswalker.
## Michiko Konda, Truth Seeker [S] ['trigger-targets', 'trigger-watcher-filters', 'sacrifice-players'] {3}{W} Legendary Creature — Human Advisor
Whenever a source an opponent controls deals damage to you, that player sacrifices a permanent of their choice.
## Mosswort Bridge [V] ['activated-other-effects', 'keywords-new']  Land
Hideaway 4 (When this land enters, look at the top four cards of your library, exile one face down, then put the rest on the bottom in a random order.) / This land enters tapped. / {T}: Add {G}. / {G}, {T}: You may play the exiled card without paying its mana cost if creatures you control have total power 10 or greater.
## Mountain Stronghold [D] ['static-subtype-or-filter', 'granted-abilities']  Land
Red legendary creatures you control have "bands with other legendary creatures." (Any legendary creatures can attack in a band as long as at least one has "bands with other legendary creatures." Bands are blocked as a group. If at least two legendary creatures you control, one of which has "bands with other legendary creatures," are blocking or being blocked by the same creature, you divide that creature's combat damage, not its controller, among any of the creatures it's being blocked by or is blocking.)
## Mystic Forge [F] ['activated-other-effects', 'rules-effects', 'library-top'] {4} Artifact
You may look at the top card of your library any time. / You may cast artifact spells and colorless spells from the top of your library. / {T}, Pay 1 life: Exile the top card of your library.
## Oathkeeper, Takeno's Daisho [S] ['trigger-targets', 'trigger-watcher-filters', 'zone-return', 'effect-condition'] {3} Legendary Artifact — Equipment
Equipped creature gets +3/+1. / Whenever equipped creature dies, return that card to the battlefield under your control if it's a Samurai card. / When Oathkeeper is put into a graveyard from the battlefield, exile equipped creature. / Equip {2}
## Obelisk of Urd [S] ['choose-on-entry', 'static-subtype-or-filter', 'keywords-new'] {6} Artifact
Convoke (Your creatures can help cast this spell. Each creature you tap while casting this spell pays for {1} or one mana of that creature's color.) / As this artifact enters, choose a creature type. / Creatures you control of the chosen type get +2/+2.
## Ori, Plate Stacker [D] ['variable-amounts', 'trigger-targets', 'destroy-nonCreature'] {5}{W}{W} Legendary Creature — Dwarf Bard
When Ori enters, destroy all artifacts and enchantments your opponents control. You gain 1 life for each permanent destroyed this way.
## Ossification [F] ['trigger-targets', 'zone-return', 'aura'] {1}{W} Enchantment — Aura
Enchant basic land you control / When this Aura enters, exile target creature or planeswalker an opponent controls until this Aura leaves the battlefield.
## Outpost Siege [V] ['choose-on-entry', 'library-top', 'modal'] {3}{R} Enchantment
As this enchantment enters, choose Khans or Dragons. / • Khans — At the beginning of your upkeep, exile the top card of your library. Until end of turn, you may play that card. / • Dragons — Whenever a creature you control leaves the battlefield, this enchantment deals 1 damage to any target.
## Path of Ancestry [V] ['scry-draw-discard', 'trigger-events', 'mana-restricted']  Land
This land enters tapped. / {T}: Add one mana of any color in your commander's color identity. When that mana is spent to cast a creature spell that shares a creature type with your commander, scry 1. (Look at the top card of your library. You may put that card on the bottom.)
## Prismatic Strands [F] ['additional-cost', 'replacement-damage-rules'] {2}{W} Instant
Prevent all damage that sources of the color of your choice would deal this turn. / Flashback—Tap an untapped white creature you control. (You may cast this card from your graveyard for its flashback cost. Then exile it.)
## Puresteel Paladin [S] ['cost-modifiers', 'static-conditional'] {W}{W} Creature — Human Knight
Whenever an Equipment you control enters, you may draw a card. / Metalcraft — Equipment you control have equip {0} as long as you control three or more artifacts.
## Return to Nature [V] ['destroy-nonCreature', 'modal'] {1}{G} Instant
Choose one — / • Destroy target artifact. / • Destroy target enchantment. / • Exile target card from a graveyard.
## Rhythm of the Wild [V] ['static-subtype-or-filter', 'keywords-new', 'rules-effects'] {1}{R}{G} Enchantment
Creature spells you control can't be countered. / Nontoken creatures you control have riot. (They enter with your choice of a +1/+1 counter or haste.)
## Rishkar's Expertise [V] ['rules-effects', 'cost-modifiers', 'multi-effect'] {4}{G}{G} Sorcery
Draw cards equal to the greatest power among creatures you control. / You may cast a spell with mana value 5 or less from your hand without paying its mana cost.
## Savage Ventmaw [V] ['trigger-grant', 'mana-restricted', 'mana-trigger'] {4}{R}{G} Creature — Dragon
Flying / Whenever this creature attacks, add {R}{R}{R}{G}{G}{G}. Until end of turn, you don't lose this mana as steps and phases end.
## Sensei Golden-Tail [S] ['counters-targets', 'previous-target-ref', 'effect-type-change'] {1}{W} Legendary Creature — Fox Samurai
Bushido 1 (Whenever this creature blocks or becomes blocked, it gets +1/+1 until end of turn.) / {1}{W}, {T}: Put a training counter on target creature. That creature gains bushido 1 and becomes a Samurai in addition to its other creature types. Activate only as a sorcery.
## Sphere of Safety [F] ['variable-amounts', 'attack-restrictions'] {4}{W} Enchantment
Creatures can't attack you or planeswalkers you control unless their controller pays {X} for each of those creatures, where X is the number of enchantments you control.
## Strionic Resonator [F] ['activated-other-effects', 'rules-effects'] {2} Artifact
{2}, {T}: Copy target triggered ability you control. You may choose new targets for the copy. (A triggered ability uses the words "when," "whenever," or "at.")
## Summon: Yojimbo [S] ['variable-amounts', 'trigger-targets', 'destroy-nonCreature', 'attack-restrictions', 'saga'] {3}{W} Enchantment Creature — Saga Samurai
(As this Saga enters and after your draw step, add a lore counter. Sacrifice after IV.) / I — Exile target artifact, enchantment, or tapped creature an opponent controls. / II, III — Until your next turn, creatures can't attack you unless their controller pays {2} for each of those creatures. / IV — Create X Treasure tokens, where X is the number of opponents who control a creature with power 4 or greater. / Vigilance
## Sword of Hours [V] ['variable-amounts', 'trigger-targets', 'dice', 'trigger-counters'] {2} Artifact — Equipment
Whenever equipped creature attacks, put a +1/+1 counter on it. / Whenever equipped creature deals combat damage, roll a d12. If the result is greater than the damage dealt or the result is 12, double the number of +1/+1 counters on that creature. / Equip {2} ({2}: Attach to target creature you control. Equip only as a sorcery.)
## Taurean Mauler [V] ['trigger-events', 'may-and-if-you-do', 'keywords-new', 'trigger-counters'] {2}{R} Creature — Shapeshifter
Changeling (This card is every creature type.) / Whenever an opponent casts a spell, you may put a +1/+1 counter on this creature.
## The Eternal Wanderer [S] ['token-activated-or-spell', 'choose-on-entry', 'destroy-nonCreature', 'multi-effect', 'attack-restrictions', 'zone-return', 'planeswalker', 'sacrifice-players'] {4}{W}{W} Legendary Planeswalker
No more than one creature can attack The Eternal Wanderer each combat. / +1: Exile up to one target artifact or creature. Return that card to the battlefield under its owner's control at the beginning of that player's next end step. / 0: Create a 2/2 white Samurai creature token with double strike. / −4: For each player, choose a creature that player controls. Each player sacrifices all creatures they control not chosen this way.
## The Wandering Emperor [S] ['token-activated-or-spell', 'rules-effects', 'destroy-nonCreature', 'planeswalker', 'previous-target-ref'] {2}{W}{W} Legendary Planeswalker
Flash / As long as The Wandering Emperor entered this turn, you may activate her loyalty abilities any time you could cast an instant. / +1: Put a +1/+1 counter on up to one target creature. It gains first strike until end of turn. / −1: Create a 2/2 white Samurai creature token with vigilance. / −2: Exile target tapped creature. You gain 2 life.
## The Wandering Rescuer [S] ['static-subtype-or-filter', 'keywords-new'] {3}{W}{W} Legendary Creature — Human Samurai Noble
Flash / Convoke (Your creatures can help cast this spell. Each creature you tap while casting this spell pays for {1} or one mana of that creature's color.) / Double strike / Other tapped creatures you control have hexproof.
## Three Tree City [S] ['variable-amounts', 'choose-on-entry']  Legendary Land
As Three Tree City enters, choose a creature type. / {T}: Add {C}. / {2}, {T}: Choose a color. Add an amount of mana of that color equal to the number of creatures you control of the chosen type.
## Tyvar's Stand [V] ['variable-amounts', 'spell-continuous'] {X}{G} Instant
Target creature you control gets +X/+X and gains hexproof and indestructible until end of turn. (It can't be the target of spells or abilities your opponents control. Damage and effects that say "destroy" don't destroy it.)
## Umezawa's Jitte [F] ['spell-continuous', 'trigger-counters', 'modal', 'planeswalker'] {2} Legendary Artifact — Equipment
Whenever equipped creature deals combat damage, put two charge counters on Umezawa's Jitte. / Remove a charge counter from Umezawa's Jitte: Choose one — / • Equipped creature gets +2/+2 until end of turn. / • Target creature gets -1/-1 until end of turn. / • You gain 2 life. / Equip {2}
## Underdark Rift [V] ['variable-amounts', 'activated-cost-kinds', 'dice', 'zone-return']  Land
{T}: Add {C}. / {5}, {T}, Exile this land: Roll a d10. Put target artifact, creature, or planeswalker into its owner's library just beneath the top X cards of that library, where X is the result. Activate only as a sorcery.
## Vexing Puzzlebox [V] ['trigger-events', 'activated-cost-kinds', 'dice', 'search-library'] {3} Artifact
Whenever you roll one or more dice, put a number of charge counters on this artifact equal to the result. / {T}: Add one mana of any color. Roll a d20. / {T}, Remove 100 charge counters from this artifact: Search your library for an artifact card, put that card onto the battlefield, then shuffle.
## Winds of Abandon [FS] ['additional-cost', 'destroy-nonCreature', 'multi-effect', 'search-library'] {1}{W} Sorcery
Exile target creature you don't control. For each creature exiled this way, its controller searches their library for a basic land card. Those players put those cards onto the battlefield tapped, then shuffle. / Overload {4}{W}{W} (You may cast this spell for its overload cost. If you do, change "target" in its text to "each.")
## Wyll's Reversal [V] ['variable-amounts', 'choose-on-entry', 'rules-effects', 'dice'] {2}{R} Instant
Choose target spell or ability with one or more targets. Roll a d20 and add the greatest power among creatures you control. / 1—14 | You may choose new targets for that spell or ability. / 15+ | You may choose new targets for that spell or ability. Then copy it. You may choose new targets for the copy.
## You Look Upon the Tarrasque [V] ['attack-restrictions', 'spell-continuous', 'modal', 'replacement-damage-rules'] {4}{G} Instant
Choose one — / • Run and Hide — Prevent all combat damage that would be dealt to you and creatures you control this turn. / • Gather Your Courage — Target creature gets +5/+5 and gains indestructible until end of turn. All creatures your opponents control able to block that creature this turn do so.

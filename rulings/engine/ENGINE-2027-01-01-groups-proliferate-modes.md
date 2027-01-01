# Engine ruling: effects on a described group, proliferate and scry in more places, then modes

Date: 2027-01-01 · **Built, reviewed and merged by Duet, Opus** (DSL schema). One build session ($10 to $15), one review. No walkthrough: no new decision type, no change to replacement, layers, copy, casting or pause/resume. If one is needed, stop and report.
Advances: ROADMAP "Later" 1; the rest of group 3 of `notes/more-cards-ranking-2026-12-31.md`, first of two slices.

**In plain terms:** the engine can destroy "target white creature" and "all creatures", but not "all white creatures". After this, every effect that works on one described permanent also works on all permanents a card describes: "Destroy all white creatures", "Attacking creatures get +1/+0", "Tap all creatures without flying". Proliferate and scry work in every kind of ability. Up to 230 cards the compiler reads already, 286 with modal spells. What could go wrong: the wrong creatures are in the group, or the group is read at the wrong moment. Nothing is needed from you.

## Counted
583 cards the compiler (`b953fa1`, 6211 supported) reads wait on engine 0.3.96; its main has moved on since (6400), so the counts can only have grown. Each ability, each effect and each mode was tried alone on the engine's own loader (`notes/probes-effect-lists/`, probe G). A card stands in the first slice that finishes it: `notes/group-3-rest-cards-2027-01-01.tsv`.

| Part | Cards | Slice |
|---|---:|---|
| Groups 177, with proliferate and scry 230 | 230 | this one, first |
| Modes, each mode an effect the engine has by then | 56 | this one, last part |
| A player chosen or each player (discard, draw, life, damage to any target) | 132 | the next |
| A card in a graveyard to hand or battlefield | 68 | the next |
| A colour in "whenever a red spell is cast", mana in lists, a counterspell in an ability | 35 | the next |
| The rest, in small kinds: "you may pay", Kindred (8), battles | 62 | later |

## First commit: "can't block" is a rule, not an ability (611.2c)
"Creatures your opponents control can't block this turn" changes no characteristic, so it also holds for creatures that arrive later that turn (Cosmotronic Wave, Wizards 2018-10-05; Seismic Stomp, Wizards 2016-06-08: and for one that loses flying later). Giving each creature there the word `cant_block` gets this wrong. INT-61 and D95's "must block" read the board at each declaration: do the same for `cant_block`, `cant_attack` and `cant_be_blocked` on a group, kept until end of turn with its description and its controller. Then the three cards held out of 0.3.96 (Cosmotronic Wave, Hazardous Blast, Pyrophobia) and nine more come in (Falter, Seismic Stomp, Magmatic Chasm ...). A single target keeps today's shape.
- **The older rules have the same fault, so mend them in the same commit.** Tried on 0.3.96 (probe J): a spell takes `cant_block`, `cant_attack` and `cant_be_blocked` on any group of creatures, **alone** and in a list with a draw or a pump, in `keyword` and in `keywords`; an activated ability takes them on your own creatures. Each gives the word to the creatures there. None of the 6400 supported cards uses one (searched), so here the right behaviour comes before "older files keep their shapes" (I13): every stamp, old or new, gets the live rule. None may be left that fixes the set. Then `notOnGroup` goes out of `composedEffects`, and the sentence about it out of `COMPILER_README.md`.
- **Small, older, same commit:** the loader throws `IndexOutOfRange` instead of refusing (I15) on Alley Evasion and You're Ambushed on the Road, as the compiler writes them today (probe K; 0.3.95 does it too). One such card stops its whole file.

## What it does
1. **Groups.** In a spell, a triggered or an activated ability: `pump`, `grantKeyword`, `addCounters`, `destroy` (and `destroyAll`, the same thing in older files), `damage`, `tap`, `untap`, on `{"of":"permanent","mode":"each", ...}` with every word `DescribedTargets.Fields` has, and `attacking: true`, which the compiler writes for a group (19 cards). One table, as D127: a row says the effect, the kinds and the slots. Asked last, so older files keep their shapes and logs (I13). The manifest says it once (I12).
2. **Proliferate** in a spell and a triggered ability, **scry** in an activated one: the effects exist, only the places are new.
3. **In lists** (D132): the same rows with `group`, so "Creatures you control get +1/+1 and gain trample" comes in by itself.

**Where:** `DescribedTargets.cs` and `ComposedEffects.cs` (tables, `Lower`), `RunDestroyGroup` (E9b), `CreateResolutionEffect`, `TriggerGroupFields` and `ActivatedGroupNodes` in `DslV06Tables.cs`, `HitsAllOf` in `EngineStackReach.cs` (what the screen shows as hit), `DescribedBoard` for `check-card`; in `docs/CODE_MAP.md` the entries of the effects named above.

## The rules, and the traps
- **611.2c:** the set for +N/+N and for keywords is fixed as the effect begins. A creature that comes later isn't in it; one that stops fitting stays in it.
- **One set for one sentence (608.2c):** "Creatures you control with power 2 or less get +2/+2 and gain flying": the second effect must not ask the description again. Two effects of a list with the same group share the set found for the first. Today such a list is refused (probe I); when groups come in it would load and go wrong.
- **All at once:** destroyed, damaged, tapped or untapped permanents change in one event; the "dies" triggers of all of them see each other (603.10a). Indestructible ones stay. State-based actions after the whole ability (704.3).
- **Nothing in the group:** the ability still resolves and its other effects happen. No target, so hexproof and shroud don't matter and nothing is checked as it resolves (608.2b).
- `other` is measured from the ability's source, a spell's `you` from its controller at resolution.
- **701.34a, 701.22b:** proliferate chooses any number, players with counters included; scry 0 is no scry.

## Last part, only if it is reached before 100,000 tokens: modes
The rule of D127, D132 and this slice inside each mode of a modal spell (53 cards of `notes/effect-list-cards-2027-01-01.tsv`, 56 here). Each mode has its own target (700.2c, 601.2c), a mode without a legal target can't be chosen (700.2a), and with two modes chosen one target that is gone stops only its own mode while the other target is legal (608.2b). Else the next slice.

## Format number
If the compiler has pinned 0.51 by then (it is the next re-pin), this slice cuts **v0.52** and 0.51 is frozen. Check just before pushing: `ENGINE_VERSION` in the compiler's `mtg_compiler/version.py`.

## Where to stop
- **Done:** open the pull request and stop.
- **At 150,000 tokens of context beyond the starting load:** finish the test you are on, write `HANDOFF.md` (what is left), push, open the pull request, stop. The first commit, groups, and proliferate with scry can each be merged alone.
- The lists that name the version, the schema and the log's readers are changed **before** the whole suite and the 1,000 games, which run **once**, at the end.

## Done when
- Real cards, one each: destroy all of a colour with an indestructible one and two "dies" triggers; attacking creatures get a bonus, in a spell and an ability; counters on each other creature; tap all without flying; untap all lands you control; damage to each creature with flying; proliferate from a spell and a trigger; Crystal Ball.
- Cosmotronic Wave, Falter and Pyrophobia with a creature that arrives afterwards and one that loses flying.
- The one-set trap above, with an ablation that asks again and fails by name; a creature that arrives after a +1/+1 gets nothing.
- `check-card` plays each on a board with one permanent that fits and one that fails by each word.
- The stack preview, an imagined game and a loop take them without a new case; `stack-preview-games` on 50 seeds.
- The supported cards (the newest count): the same result as the version before. Seeds 0 to 999: the same logs for the same cards.
- Contract, checker and player folders in `dist/`.

## Hard limits
Checklist: `notes/engine-slice-checklist.md`. No per-card code. No supported card lost, games no slower.

## After this
The next slice: players (132), cards in a graveyard (68) and the small ones (35), 235 cards; its ruling is written by this slice's reviewer after counting again. Then `notes/engine-ask-price-facts.md`, then group 4's rest.

## Readings for the user
None.

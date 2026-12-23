# E9a review, rules half (engine PR 33, head 930f6dc)

2026-12-23. Read: engine code diff, card files, INT-55/56, D91, against `ENGINE-2026-12-23-e9a-equip-casting-costs.md` and the walkthrough review (branch `claude/project-thread-h3if33`, cc4aa64). By reading only: no build, no tests run, CI not looked at. CR numbers are those in the ruling and walkthrough review; the CR text was not reopened.

**Result: no blocking findings in this half.** The merge still needs the tests half and green CI on the head.

## Agreed by Sir, 2026-12-23 18:33Z (record in the final review)
- "The first equip ability you activate each turn" counts equips made before Kíli or Bruenor arrived (INT-55). Code: `EquipsThisTurn`, counted from the activation event, reset for every player each turn.
- Kíli with Bifur draws one card (603.2d, INT-56). Code: additional triggers are counted first, then `QueueWatcher` stops at the limit. Support Sir cited: a magicjudge (Tumblr) answer on Elesh Norn + "triggers only once each turn".

## Cards
| Card | Verdict | Checked |
|---|---|---|
| Kíli | ok | Matches the oracle text in the compiler repo. Free equip only with an enduring story; draw limit is per object (400.7) |
| Bruenor | ok | {0} replaces the whole printed cost, first equip only; two such permanents still give one (118.9a). +2/+0 per attached Equipment |
| Forge Anew | ok | Instant-speed equip lifts only the sorcery-timing gate, only for `equip`, only on your turn (702.6a, 602.5d). Entry return targets an Equipment card in your graveyard |
| Puresteel Paladin | ok | Equip {0} granted while you control 3+ artifacts; printed equip stays (702.6d). A {0} equip asks no cost question but uses up "the first" |
| Flawless Maneuver | ok | Anyone's commander counts (903.3d). {0} replaces only the mana cost; tax, increases and reductions still apply (118.9d) |
| Cyan | ok | Matches the oracle text. The card being cast is passed to the count. Watchers and cards are read from before the event (603.10a), one trigger per event (603.2c), owner's graveyard (404.2), tokens left out (108.2b) |
| Excalibur | ok | Historic = legendary, artifact or Saga (700.6); equip restricted to legendary |

Bruenor, Forge Anew, Puresteel, Flawless Maneuver and Excalibur were compared with their texts from memory, not with the oracle file.

## Cost before targets: yes
- Equip: `ContinueActivationChoices` asks `EquipChoice` first, then targets, then other costs (601.2b, 601.2c, 602.2b).
- Spells: `SpellChoice` is asked before `ChooseCastTargets`; the total is worked out after (601.2f).
- An option that can't be paid is refused with a reason, not an exception (I15).

## Six required changes
1. Limit after additional triggers: done in code. Tests are the other half's.
2. INT-55 sources and a separate INT-56: done.
3. Refusals by name: present in code for `limit`, `freeFirstEquip`, `equipAtInstantSpeed`, `alternativeCost`, `leavesGraveyard`, graveyard `per`, `historic: false`. Tests are the other half's.
4. Written-out equip refused from v0.40: done (`IsWrittenOutEquip`); older files load.
5. Batch grep: the report says effects take one card out of a graveyard at a time (`EngineZoneReturns.cs` 69 and 79). Taken from the report, not repeated.
6. File ownership, PlayerApi 1.13.0: D91 and the commits agree.

## Refusal reason, f4f2380: right
"Triggers only once each turn" outside a printed "whenever a permanent enters" ability is legal Magic the engine lacks, so `Unimplemented` is correct and `Constraint` (malformed) was wrong. The manifest gains `triggerLimit`, and granted triggers are now covered too.

## Findings
- **F1, not blocking.** INT-55 and INT-56 don't say that Sir agreed. Add it in the next engine slice.
- **F2, not blocking.** `IsWrittenOutEquip` recognises one exact form; e.g. a written-out "equip legendary creature" (extra `supertypes`) also matches, but an added second effect does not. The README tells the compiler to use the keyword, which is enough for now.
- **Known gap, not this PR.** Ward is charged as part of the cost (D29), not as a trigger (702.21a). Sir has asked for a slice of its own; list it as a known rules gap in STATUS.

## Not reached
- The loader and schema diff (`Dsl.cs`, `DslV06.cs`, `DslV06Tables.cs`, `card-dsl.v0.40.json`) beyond the refusal code above, `Describe.cs`, and the preview and mana-payment changes.
- `GraveyardCardView`, and how the granted equip is built from the static.

---
# Part 2 (2026-12-23, same head 930f6dc)

By reading only; no build or tests run. CR text checked in `docs/cr/MagicCompRules_20261106.txt`. **No blocking findings.** This part stopped at its context cap; see "Still not reached".

1. **Puresteel Paladin's granted equip: ok.** It is a `grantAbility` static on Equipment you control, `asLongAs` you control 3+ artifacts, and adds a second activated ability with keyword `equip` and cost {0}. The printed equip stays usable (702.6d; official ruling 2020-08-07). It has the normal sorcery timing and target (702.6a) and counts as an equip for INT-55. Once activated it no longer needs the Paladin or three artifacts (113.7a; official ruling); the test's comment says this, but the test never removes the Paladin or an artifact. The loader refuses granting equip to anything but Equipment.
2. **Card text: all five match** the oracle text stored in mtg-compiler `data/oracle/`: costs, types, P/T and every ability. Official rulings (`tools/card_rulings.py`) agree too: Forge Anew covers equip variants, not reconfigure; Flawless Maneuver counts anyone's commander; Excalibur's discount counts legendary, artifact and Saga.
3. **Loader and schema: only partly read** (the granted-equip refusal and the `leavesGraveyard` entry points). Nothing wrong seen there.
4. **Preview and mana payment: ok.** Offers price an equip at {0} when that is allowed; the printed cost has its own affordability check, and an unaffordable choice is refused with a reason (601.2h, I15). The choice comes before targets (601.2b, 602.2b) and is carried through target choice and payment. {0} replaces all printed costs, not only mana. The preview takes the first affordable way, {0} first, and records that assumption.
5. **Descriptions: ok** for the new wording of Forge Anew, Puresteel, Flawless Maneuver, Bruenor's free equip, "historic" and "triggers only once each turn". Read in code, not printed.
6. **"No effect moves several cards out of a graveyard at once": not fully confirmed.** The `MoveZoneTo` spell effect moves one target. `EngineZoneReturns.cs` 69 and 79 were not opened. The claim is about effects only, and one non-effect case exists: see F3.

## Findings, part 2
- **F3, not blocking.** State-based actions can move two commanders of one player (partners) from the graveyard to the command zone together (903.9a, 704.6d, 704.3). Cyan should then trigger once (603.2c). `EngineWatchers.cs` says a state-based batch is one trigger group, checked once, so this should be right, but it was not run. Add a test with two partner commanders in the next engine slice; the present batch test uses a hook.
- **F4, not blocking.** Extend the Puresteel test: activate equip {0}, drop below three artifacts, and check that it still resolves (113.7a).

## Still not reached
- The rest of the loader diff (`Dsl.cs`, `DslV06.cs`, `DslV06Tables.cs`) and the schema comparison v0.39 to v0.40.
- `EngineZoneReturns.cs` 69 and 79, and `GraveyardCardView`.

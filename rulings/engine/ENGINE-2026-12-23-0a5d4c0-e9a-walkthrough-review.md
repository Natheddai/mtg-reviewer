# Walkthrough review — E9a: equip and casting costs

Date: 2026-12-23 · Reviewed: mtg-engine `0a5d4c0`, `docs/walkthroughs/2026-12-23-e9a-equip-casting-costs.md`, against `ENGINE-2026-12-23-e9a-equip-casting-costs.md` and the CR of 2026-11-06.

**Verdict: approved with changes.** Code may start; no second walkthrough. No question for Sir. The probes were not rerun.

## Changes the builder must make
1. **Row 8 limit goes last.** Work out the number of triggers including Bifur's `extraTrigger` (603.2d), then cap it at what is left this turn (0 or 1). Mark it used only when the ability really triggers. Tests: Bifur + Kíli, one card, with Bifur arriving before and after the first draw; two Dwarves at once.
2. **INT-55 cites its support.** Replace "no official ruling found" with "none on equip; same reading in the rulings quoted under B". Keep level 1 for the words and list those rulings as level 2 by analogy. Add a separate INT entry for A (603.2d, level 1; judge-style answer, level 4).
3. **Refusals by name, one test each:** `limit` on a trigger with any value but `oncePerTurn`; `freeFirstEquip` for players other than `you` or with another `while`; `equipAtInstantSpeed` without `while: turn you`; `alternativeCost` with another cost or condition; `leavesGraveyard` with another controller or without "one or more"; `per` graveyard cards on anything but the card's own cost; `historic: false`. "Do this only once each turn" (603.2h) is a different ability and must not load as row 8.
4. **An equip written out as a plain `activated` ability** passes today but has no `Keyword`, so it would escape rows 1 and 2 silently. Refuse it by name if it can be recognised (attach this Equipment to a target creature you control, sorcery speed); otherwise say in `COMPILER_README.md` that equip must use the keyword. Check that no card in `src/cards.json` or `data/shapes/` does it.
5. **Row 6 batches:** confirm by a grep in the build report that no effect moves several cards out of a graveyard at once. If one does, test it through that effect, not only by the hook.
6. **File list:** `Amounts.cs`, `EngineActivated.cs`, `EnginePreview.cs`, `PlayerApi.cs` and `Decisions.cs` are not "this slice only"; E9b changes them too (see C). E9a takes PlayerApi 1.13.0; if E9b changes the surface, it takes the next number after merging.

## A. Bifur with Kíli: one card
603.2d: "rather than simply determining that such an ability has triggered, determine how many times it should trigger, then that ability triggers that many times." Kíli's own text says how many times it may: once each turn. Bifur raises the number; it doesn't lift the limit.
- No official ruling says this in words. The Scryfall rulings file (2026-11-13) has none pairing "additional time" with "only once each turn".
- A 2024 rules answer on the same pair of effects (Delney and Welcoming Vampire) says it "will just trigger once", citing 603.2d: https://tappedout.net/mtg-questions/can-dhelney-make-welcoming-vampire-trigger-again (persuasive only; answerer not confirmed as a judge).

## B. "First equip ability you activate each turn" counts earlier equips: yes
Official rulings on the same wording:
- "An ability that triggers whenever you gain life 'for the first time each turn' won't trigger if you gain life during a turn before the permanent with that ability is on the battlefield, even if you gain life again later in the turn."
- On "your second spell each turn": "Spells you cast in a turn before that creature entered the battlefield will count."

These are about triggers, not costs, but they read "first/second … each turn" as a fact about the turn.

## Checked against the CR and accepted
- **Order:** the {0} choice is announced at 601.2b, before targets and before the total is fixed at 601.2f; 602.2b applies this to equip. Increases and reductions apply to the alternative cost (118.9d); one alternative only (118.9a); mana value unchanged (118.9c). Commander tax still counts (903.8). Counting ward as part of the cost is the engine's existing declared approximation (D29); by 702.21a it is a trigger.
- **Row 2:** lifting only the sorcery-timing gate (702.6a, 602.5d) is right.
- **Row 3:** any of several equip abilities may be used (702.6d); an ability on the stack is independent of its source (113.7a).
- **Row 5:** generic mana only (118.7a); a card cast from the graveyard is already on the stack when costs are fixed (601.2a, 601.2f), so leaving it out of the count is right.
- **Row 6:** leaving a graveyard looks back in time (603.10a); one trigger per event (603.2c).
- **Row 7:** historic is legendary, artifact or Saga (700.6). Build it.

## C. Where E9a and E9b will conflict
Both walkthroughs list: `Cards.cs`, `Describe.cs`, `Dsl.cs`, `DslV06.cs`, `DslV06Tables.cs`, `Engine.cs`, `EngineWatchers.cs`, `EngineActivated.cs`, `EnginePreview.cs`, `Selectors.cs`, `Amounts.cs`, `Events.cs`, `Decisions.cs`, `PlayerApi.cs`, `ManifestOracle.cs`, `FuzzTests.cs`, `CheckCard.cs`. Possible: `State.cs` and `Serialization.cs` (E9b adds a player-counter event but does not list them). In these, add new cases at the end of a list and don't move existing code. E9b's own file list, verbatim:

> Built in full: Ori (2), Hammers of Moradin (3 + `keyword: myriad`), Michiko (5), Karn's Bastion (1). Auron (4): no planeswalker attack. Oathkeeper (6): no changeling.
> Row 12: not designed here, only if room. No row needs casting, layers or replacement code.
> 
> ## 8. Code and tests
> - **New:** `EngineE9b.cs`, `BatchE9bTests.cs`, `data/shapes/e9b-*.json` (six).
> - **Changed** (engine): `Engine`, `EngineWatchers`, `EngineE8b`, `EngineLists`, `EngineActivated` (`AbilityRun` and runner cases only), `EngineZoneReturns`, `Selectors`, `Amounts`, `Cards`, `Events`, `Decisions`, `PlayerApi`, `EnginePreview`, `Describe`, `Dsl`, `DslV06`, `DslV06Tables`. Tests: `FuzzTests`, `CheckCard` (opponent damage), `ManifestOracle`, `PreviewTests`.
> - **Overlap with E9a:** likely the DSL files, `Cards.cs`, `Describe.cs` and `EngineActivated.cs`.

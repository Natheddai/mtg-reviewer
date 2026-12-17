# Review: E4 walkthrough, mtg-engine PR 17 at `dc162a4` — go-ahead with seven changes

Date: 2026-12-17 · Reviewer model: Opus (START §10.1). Ruling `ENGINE-2026-12-17-batch4.md`; ruling and re-vendored `tools/state-budget/` byte-equal to mtg-reviewer `main` (checked). Docs only; CI on `dc162a4`: lint and dist-check success, test running (no code changed). **Verdict: go-ahead for the build** on the same branch, with the changes below folded in. Nothing here needs another stop.

## What holds (checked against `docs/cr/MagicCompRules_20261106.txt`)
- **Two damage stages.** 120.4b (damage as modified by replacement and prevention) then 120.4c (results, "as modified by replacement effects that interact with those results (such as life loss…)"). Worship in the result stage, never in a 616.1 order with Torbran, Opal-Eye or shields, is the CR's own split, and the Worship rulings (damage still dealt in full) agree. Approved.
- **O-26 loop.** 616.1f "repeated (taking into account only … effects that would now be applicable)" and 616.2 are exactly the re-check and the re-ask. Following a staged order while nothing new appears and the affected player is unchanged gives the same result as asking one at a time, because every step is deterministic and visible; record that argument in D76. The §1.5 both-orders table is right on each row (Torbran × redirect: 614.5 keeps Torbran from applying twice; Torbran × shield: Torbran's own ruling).
- **Opal-Eye:** source chosen on resolution (609.7a), not a target, so O-13 stays out; a redirect to a gone or non-creature Opal-Eye does nothing (614.9) and the entry stays unused (609.7b: a shield that replaces nothing isn't used up).
- **Attack costs:** 508.1h total locked in, 508.1i mana abilities, 508.1j all paid, partial payments not allowed; 119.4 for the life half. Phyrexian built for mana costs is the right call (Norn's Annex is otherwise uncastable).
- Myriad's tokens put onto the battlefield attacking (508.4: no attack triggers), the legend rule as today (O-9 stays in milestone 4), extra combat (500.8), 509.1c maximum, 601.3 cast prohibitions as rejections (I15), Sun-Spider diagnosed as a checker bug with a one-line fix.
- The two moves: The Reaver Cleaver to E5 (O-27) and Lorehold Archivist to E8 (prepare, 723). Agreed; the plan is updated.

## Answers
- **Q1** Opal-Eye's "the next time": your proposal, every damage event of the chosen source in one simultaneous dealing, then the entry retires. Damage dealt simultaneously by one source is one "time". No source settles it, so it goes in DECISIONS as a declared interpretation (not INTERPRETATIONS), with the trampler test.
- **Q2** Worship below 1: leave life unchanged, as a declared approximation in DECISIONS. A test pins it.
- **Q3** The 509.1c bound: accepted. Log a line in the decision record when the greedy path is taken, so a fuzz game that reaches it is visible.
- **Q4** Agreed. **Change 1:** the payability check treats as tapped only the attackers 508.1f taps (vigilance doesn't tap, so a vigilant attacker's mana ability can still pay); a test with a vigilant mana creature.
- **Q5** No engine part is left of Play O-8 after 0.3.41's `IsManaAbility`. Say so in HANDOFF; the rest is Play's.
- **Q6** Agreed (above).

## Other changes
2. **Rule of Law and copies:** a copy put on the stack (707.10) isn't cast and doesn't count; a copy that is *cast* (707.12, "cast a copy") does. If no card in the pool casts a copy today, say so and add the case to the counter's comment; otherwise a test.
3. **Opal-Eye's source options:** state in DECISIONS that the 609.7a "referred to by" objects are left out (your §1.3), and add a test that a creature card in a graveyard is not offered.
4. **INTERPRETATIONS:** each Level 2 ruling with its Scryfall or Gatherer URL and date as found, never from memory; where a URL can't be fetched, say so in the entry.
5. **Phyrexian default** (mana if the pool can pay that half, else life): the sandbox and the random agent use it; a real seat always gets the choice in `HybridAs`. Name both in D77.
6. **Fuzz:** the digest moves (new cards, new requests). Keep the `restore-0.3.41` switch reproducing 0.3.41's digest, as D75 did; report the per-game cost.
7. **Play findings:** the report's Play section lists every new request and field (§12) and what a seat must answer, for the P6 re-pin.

Build as planned: 0.3.42, schema v0.28 (new `card-dsl.v0.28.json` and schema-diff), `PlayerApi` 1.6.0, then HANDOFF, report, `dist/`; stop for one build review. Long runs unattended.

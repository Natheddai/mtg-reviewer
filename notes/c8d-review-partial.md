# C8d review, partial (compiler PR 22, head eeb2713)

## 1. Nine deck cards vs Oracle text
- OK: Dáin, Thorin, Koll, Magda, Sigarda's Aid, Explore, Iron Hills Blacksmith, Bifur (output/decks JSON read field by field).
- **WRONG: Fíli the Pathfinder.** "Fíli or another nontoken Dwarf you control enters" compiles to only
  `{controller: you, token: false, subtypes: [Dwarf]}` (the old batch5 collapse). "Fíli" means the object itself whatever
  it is (CR 201.5; 603.6a), so a token copy of Fíli (or Fíli entering without the Dwarf type) must trigger; compiled, it does not.
  The ruling's table names `selfOrAnother` and COMPILER_README "0.3.55" gives `{anyOf:[{self:true}, W(other:true)]}`; batch2.py/batch5.py
  never emit it and no compiler test covers it (ruling section 4). The correct JSON passes the vendored check-card (run by the review).

## 2. Koll "if it was enchanted or equipped" as a filter on the dying creature
OK, equivalent. Intervening if is checked when it would trigger and again on resolution (CR 603.4). The condition is past
tense about the dead creature: the trigger looks back (603.10a) and resolution uses last known information (608.2h), so the
second check can never differ from the first. Engine tests Test_E8a_Row4_WhoComesBack and _AllLeaveTogether cover it.

## Part 2 (same head eeb2713)

## 3. Bifur's shared change: 15 cards vs Oracle text. NOT BLOCKING
All 14 others compiled and read field by field (Backup Agent, Bond Beetle, Briarknit Kami, Dauntless Survivor, Generous
Visitor, Iron Bully, Ironpaw Aspirant, Ironshell Beetle, Jeong Jeong's Deserters, Koth of the Homestead, Mm'menon, Satyr
Grovedancer, Supply-Line Cranes, Timberland Guide): trigger, source filter, counter kind and count, any target creature
(no controller or "other" limit) all match; keywords kept. The shape is manifest `triggerListTarget` (0.36, engine 0.3.53).
"you may" keeps `optional`; -1/-1 counters stay refused. Checker pass is a smoke cast, not a played game.
The rule is narrow, not wrong: it covers only the bare word "target creature". Triggered "+1/+1 counter on [another]
target creature you control" is still refused, though `triggerListTarget` allows any `controller` (C8e).

## 4. Does the Fíli fault hit other cards?
**Newly supported: only Fíli** (text search over the 32 for "or another"; Koll is plain "another", correct). BLOCKING: Fíli only.
**Already supported before C8d (not blocking, older batch5 collapse, O-31):** 34 other fully supported "[this creature/name]
or another X" cards lose the self part the same way. Visibly wrong: Arahbo (token copy of itself), Headless Rider (same,
dies), Mycoid Shepherd (dies with power below 5 must still trigger), Loran (a non-legendary copy of Loran). Deck cards with
the collapsed shape: Giott, Hammer of Nazahn, Scourge of Valkas, Thorin King of Durin's Folk (all self-matching by type
in normal play). `selfOrAnother` covers `entersBattlefield` only (no `dies`, no `anyKeywords`/`anySubtypes`/`stats`).

## 5. oracle_v06.py vs ManifestOracle.cs.txt, and changed tests. NOT BLOCKING
All C# hunks (protection `from`, ruleStaticWhile, ruleStaticPlayers, ward cost, creatureOnlySince, implementedSince,
selfOrAnother, filteredAffected fieldsSince, token constraints, search filter/destination, diedCard, sacrifice count)
have a matching Python branch with the same conditions. The C# file matches VENDORED-engine-0.3.55.sha256.
Changed tests (`git diff` with version bumps 0.37->0.38 normalised away): only the engine commit in
test_engine_checkcard, one manifest list in test_oracle_e1 (`staticAffected` added by the manifest), and two
`SUPPORTED` entries added in test_oracle_v06 for shapes the regenerated random corpus no longer draws. Golden cards
differ only by the dsl stamp. None weakened. (The random corpus still has `engineVerdicts: null`, as before.)

## 6. Other newly supported cards, and counts. NOT BLOCKING
Beanstalk Wurm, Beorn, Blur of Heroism, Katara, Boneclub Berserker, Borderland Behemoth, Earth Servant, Guidelight
Synergist and Tempest Djinn match their Oracle text. With part 1's nine and point 3's fourteen, **all 32 newly
supported cards have been read**; Fíli is the only wrong one.
Counts recomputed from card-status.tsv against origin/main: 32 gained, 0 lost, no other status moved, 4144/32502;
basics excluded Dain 59/79, Frodo 60/76, Slow Samurai 46/73, Vrondiss 52/77. Matches HANDOFF and deck-report.
(Precon 150 and own 196 not recomputed.) CI on eeb2713 (report commit): `lint` success, `test` and `corpus-line`
still running at 16:54Z; check before merge.

## Fix round must do
1. (BLOCKING) "Fíli or another nontoken Dwarf you control enters" must compile to
   `source: {anyOf: [{self:true}, {of:permanent, controller:you, token:false, subtypes:[Dwarf], other:true}]}`
   (manifest `v06.selfOrAnother`, DSL 0.38, `entersBattlefield` only). The reader is the shared
   `batch5.self_or_another`, so other "[self] or another X enters" cards will change too: expected.
   Keep the old reading where `selfOrAnother.fields` cannot express W, and for `dies`.
2. Add tests for the shape (and the refusal without the manifest key); check `roundtrip_v06` renders it.
3. Regenerate outputs and golden files; counts should not drop (run the checker, .NET installed); update report/HANDOFF
   and narrow O-31. CI green on the new head.

## For C8e
- Triggered +1/+1 counters on "[another] target creature you control" (and other qualified creature targets): allowed by
  `triggerListTarget`, still refused. Deck card: Feat of Resistance is in the text-search hits (check its full wording).
- Old self-or-another collapse that fix 1 cannot reach: Headless Rider, Mycoid Shepherd (`dies`, needs an engine shape:
  relay ask), and any `enters` case with keyword/stat/anySubtypes filters.

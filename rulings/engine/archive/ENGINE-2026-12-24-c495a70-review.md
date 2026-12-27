# Review: engine PR 40, convoke and mana that triggers when spent (head `c495a70`)

**Verdict: approved and merged** (`2d360ac`). Date: 2026-12-24. Reviewer: Opus, one fresh session (Duet), which did not build it. Ruling: `ENGINE-2026-12-24-convoke.md`, walkthrough `notes/convoke-walkthrough.md`. Engine 0.3.63, DSL v0.43 (still open), D97, O-55 closed, PlayerApi 1.19.0.
CI at the head, all green: 1,598 tests (1,588 in `suite`, 10 in `surface`), 1,000 random games in four jobs with every floor met, `dist-check`, `lint`. `suite` took 17 minutes (https://github.com/Natheddai/mtg-engine/actions/runs/51609237911).

**In plain terms:** you can now tap creatures to help pay for a spell, and mana remembers what it is for when it is made in the middle of paying. Obelisk of Urd and The Wandering Rescuer (Slow Samurai) and Path of Ancestry (Vrondiss) are new. They count in the deck line after the next compiler slice that uses DSL v0.43.
**Not built:** row 4, Banner of Kinship (Slow Samurai). It stays on the same ruling with no new plan; the Builder project decides when it comes.

## Checked
- The whole `src/MtgEngine` diff against the ruling, the walkthrough, `docs/INVARIANTS.md` and the CR; all new tests; every rewritten test; D97 and `PLAYER_API.md` §4n. The three card files against the stored card texts and every Wizards ruling on them.
- **Step 1 is done, every line of it:** restricted mana in the pool, the Orb's haste both ways, the suggested answer, the die of a sacrificed source, one trigger for each player hit, Shattered Angel's shape, Thorin beside Magda, the {X} texts, §4m, D96. Taking the die and the "each player" change out again makes their tests fail.
- **The last look before payment** (`CastStillPayable`, every cast): right. It runs before anything is paid, so taking the cast back is what 734.1 asks for. Finding 1 is what it doesn't cover.
- **"One or more creatures deal combat damage to a player"**, once for each player: right (603.2c). None of the 4,295 cards the compiler ships has this trigger, so no supported card plays differently.
- **Older cards play as before.** The first 31 random games are byte for byte the same on 0.3.62 and 0.3.63, except the one that now has the convoke deck.
- **Paying, played against a second opinion:** 1,499 random boards (creatures of several colours, creatures that make mana, Treasures, two-mana artifacts, lands, mana in the pool; 16 costs with {C}, hybrid and Phyrexian symbols; convoke and improvise), each compared with a small search written for this review. The offer, the refusal and the suggested answer were right on every one: 829 cast, 670 rightly refused.
- **What the report calls untested,** played here and right: the owner of a borrowed creature, a bystander and the caster leave at the last payment step; the caster leaves while a sacrificed source waits; a permanent that stops counting because of the sacrifice (improvise with an Equipment that makes its creature an artifact); a blocker tapped for convoke still blocks and deals its damage; Path when an opponent controls your commander, or it is in the graveyard. None had to hold the merge: the code they reach is shared with cases that are tested. New `LeaveForced` positions aren't needed; the probes are the cheaper form.
- **An alternative cost paid with creatures** can't be tested yet: the only alternative cost in the engine is {0}. The slice that adds another owes it.
- **D97's limits** agree with the rules they cite (734.1, 903.3e, 603.2d, 603.7e, 106.6a), apart from finding 2.

## Speed
No slowdown. Seeds 0 to 14 play the same games on both versions; run alone, twice each: 0.3.62 0.57 ms per action, 0.3.63 0.53. The target is 0.66. The report's 0.79 and 1.46 were the busy machine.

## DSL, and cards the compiler ships
`card-dsl.v0.42.json` is byte for byte what 0.3.60 shipped; v0.43 has only gained fields. All 4,295 cards that compiler `7a002ab` compiles were run through `check-card` 0.3.62 and 0.3.63: none got worse. Shattered Angel, Old Gnawbone and Seshiro the Anointed, wrongly failed until now, pass, so the next re-pin counts three more legal cards; none is in the four decks. In the four decks' files only Thorin, Company's Leader changed: it passes beside Magda now.

## Findings, none blocking
| # | Finding | Supported card? | Goes to |
|---|---|---|---|
| 1 | **A cast can stop the game with an error.** A source that counts ("{T}: add {G} for each creature you control") is chosen together with a creature sacrificed for mana, and the creature is used first. The count drops, the mana no longer pays, and the engine throws "unpayable at commit". Old: 0.3.62 does the same. The last look sees it, but treats it as an engine bug unless some player has left the game | none: no compiled card has such a source with {T} alone | Auras, step 0; failing test ready |
| 2 | **The list of what isn't a creature type is incomplete.** Artifact types Book, Communicator, Heartwood and Vibranium and the enchantment type Plan are missing (205.3g-h, in the engine's own `docs/cr/`). With Codie, Vociferous Codex as commander, casting Living Library with Path's mana scries, and it shouldn't | none in the four decks; only artifact creatures that are Books | the same |
| 3 | Right code that no test holds: the cases played above. In `Test_Path_WhichSpells` the stolen commander is checked only `if` the mana is still there | none is wrong | the same; tests ready |

The tests are in `notes/convoke-review-probes.cs.txt`.

## The report's Magic scenarios
All three are right.
1. The Rescuer, cast in response with the targeted Samurai tapped for it: the removal spell finds a hexproof creature and does nothing (608.2b, 702.11b).
2. {3}{W}{W} with one white and four green creatures and no lands: can't be cast, the second {W} has nothing to pay it (702.51a).
3. A Samurai cast with Path's mana and countered: you still scry 1. The trigger comes when the mana is spent and resolves first (603.7a; ruling 2020-11-10).

## Generality
Convoke is the general rule: any spell, any cost, {X}, commander tax, cost reductions. The same data runs improvise. Mana that triggers takes draw, gain life or scry with a printed number, for you; what runs it is general, and the next card that needs more opens the wording. "Tapped" and "untapped" work for any group a static ability gives a bonus, a keyword or an ability.

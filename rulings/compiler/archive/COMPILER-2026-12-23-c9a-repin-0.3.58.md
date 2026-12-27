# Compiler ruling — C9a: re-pin to engine 0.3.58, thirteen deck cards, wrong-card fixes and a text check

Date: 2026-12-23 · **Builder model: Sonnet. Reviewer model: Sonnet.** Walkthrough: no (START §10.5). Milestone 3; compiler half of engine E9a **and** E9b, with one re-pin. **Final: start now** (E9b is merged). Replaces the 0.3.57 draft.

**In plain terms:** thirteen more of your deck cards become playable, eight cards that were compiled wrongly are fixed or refused, and a script from now on compares every working card with its real text. Nothing is needed from you.

Order: 1, 2, 3, 4, 5, 6. If the session runs short, drop section 5 first; 1 to 4 are not optional.

## 1. Re-pin 0.3.56 → 0.3.58, DSL 0.39 → 0.41
Vendor from `relay/engine-contract-0.3.58/` and `relay/engine-checkcard-0.3.58/` (only what code or tests read, unchanged, sums checked). `COMPILER_README.md` "0.3.57" and "0.3.58" give the JSON and win over the table below. Read the manifest tables, don't copy them (C3). Restamp every test that names the old version (`grep -rn '"0\.39"' tests/`).

**Cards that drop out:** the engine now refuses, in every DSL version, a card that reads "the chosen" type or colour without choosing one (607.2d); the schema-diff doesn't show it. Compare `card-status.tsv` before and after the re-pin alone and list each card lost and why. One that prints the choice is fixed in the compiler; one that never chooses stays refused.

## 2. The thirteen deck cards
| Card (deck) | Shape |
|---|---|
| Kíli (D) | static `freeFirstEquip` with an enduring story; draw on "another Dwarf or Equipment" entering, `limit: oncePerTurn` |
| Bruenor (D) | `freeFirstEquip`; +2/+0 for each attached Equipment |
| Excalibur (D) | costs less by the total mana value of `historic` permanents; equip legendary creature |
| Forge Anew (F) | entry return of an Equipment card; `equipAtInstantSpeed` and `freeFirstEquip`, both on your turn only |
| Flawless Maneuver (F) | `alternativeCost` {0} while you control a commander |
| Puresteel Paladin (S) | optional draw on Equipment entering; `equip {0}` granted with three or more artifacts |
| Cyan (S) | costs {1} less for each creature card in your graveyard; trigger `leavesGraveyard` |
| Ori (D) | triggered `destroy` with `mode: each`, then `gainLife` with `destroyedThisWay` |
| Hammers of Moradin (D) | printed `myriad`; `tap` with `controller: eachOpponent`, up to one |
| Auron (S) | `addCounters` on self, then `reflexive` with `when: countersPut` (one whole shape) |
| Michiko Konda (S) | `sacrifice` with `controller: triggerPlayer` on a `dealsDamage` trigger |
| Oathkeeper (S) | `zoneReturns.diedCardToBattlefield` and `zoneReturns.exileHost` |
| Karn's Bastion (S) | activated `proliferate` |

D = Dain, F = Frodo, S = Slow Samurai. Take each card's exact words from the oracle file. The other cards these shapes cover **whole** come along; recount from `card-status.tsv`. Refuse by name what the engine refuses:
- any other alternative cost or condition; `limit` outside a printed "whenever a permanent enters"; "do this only once each turn" (603.2h, another ability); `historic: false`;
- `proliferate` in a spell or a trigger; "destroyed this way" in a spell (Fumigate) or for anything but your own life gain; "for each opponent, up to one target" with any other effect or permanent type;
- equip is always the keyword, never a plain activated ability.

## 3. Cards that count as working but are wrong (user's card check)
1. **Vivien's Jaguar** (breaks C4): `batch5.drop_unsatisfiable_planeswalker_conditions` drops the ability but reports nothing, because `_bind_activation_restriction` already took the "Activate only if you control a ... planeswalker" sentence. Report the ability's own sentence as residue. General rule to test: an ability that is dropped always leaves residue.
2. **Elvish Regrower, Golgari Findbroker, Dundoolin Weaver:** "target permanent card from your graveyard" lost "permanent", so instants and sorceries were legal (110.4a). Write `anyOf` of the four permanent types the manifest's `cardTypes` has: Artifact, Creature, Enchantment, Land. Checked for this ruling: 0.3.58 accepts it as a triggered graveyard target.
3. **Agony Warp, Martial Glory, Seeds of Strength, Bounty of Might:** separate "Target creature" sentences share one target; each "target" picks its own (601.2c; Agony Warp ruling 2017-03-14). Refuse by name a spell that says "target" more than once with the same noun, until the engine can ask for each.
4. **Mycoid Shepherd:** its own power doesn't matter (ruling 2009-05-01). The engine has no two-part source for `dies` yet, so refuse "this creature or another X" on `dies` whenever X has a filter this creature may fail by itself: power, toughness, a keyword, "legendary". Where X is only a type it has printed (Archghoul of Thraben, Headless Rider), keep the declared approximation (O-31) until the engine half lands (ruling E10, step 4).

Rakish Heir is an engine fault, fixed in E10: no change here.

## 4. Text check in CI, and two guards
**Text check** (user, 2026-12-23). Start from `relay/card-check/render_check.py`; unlike other relay files, this copy is the compiler's to extend.
- It turns every fully supported card back into rules text and compares it with the official text. It imports nothing from `mtg_compiler/`; a test pins that. New wordings are written from what the JSON means (`COMPILER_README.md`), never by looking at the pattern that produced it.
- Run it in the `corpus-line` job, on the cards that job has just compiled (no second compile). It takes seconds.
- **It fails on `flag` and on `unread`** unless the card is on a reviewed list: one small file, `name | reason | hash of the compiled card and its text`, so an entry lapses when either changes. Known legitimate entries: planeswalker or battle halves the engine can't have yet (Archon of Absolution, Baird, Norn's Annex, Beamtown Beatstick, Thorin Company's Leader). The cards of section 3 are fixed, never listed.
- Tried for this ruling on the 205 published deck cards: 192 match, 4 flagged, 9 unread. Unread are C8e's new shapes (`lookTop`, `pay`, `choose`, `gainsLife`, a counted `moveZone`): give them wordings, and the shapes of section 2 as well. Flagged besides Norn's Annex and Thorin: **Koll** (another wording of the same thing) and **Torbran** (the manifest's `eachOpponent` target there also covers permanents: check the README, then add the wording).
- Prove it bites: a dropped word, a changed number and a missing ability each make it fail.
- **It replaces** the random sample of 20 cards, in the report and in the review: the reviewer reads the new lines of the reviewed list instead.

**Guards** (user, 2026-12-23):
- **Test copies of real cards:** one test compares every card in the tests and fixtures that has a real name with the oracle file: name, cost, types, power/toughness and rules text. Any difference fails. A card simplified on purpose gets a made-up name.
- **Official rulings:** for the new deck cards, each ruling that affects how the card is *written* gets a test citing it. These do: Forge Anew 2023-06-16 (reconfigure isn't equip; equip variants are), Flawless Maneuver 2020-04-17 (anyone's commander), Cyan 2025-06-06 (one trigger for several cards), Excalibur 2024-07-05 (what is historic; its mana value stays 12), Auron 2025-06-06 (the target belongs to the second ability), Oathkeeper 2004-12-01 (the card's type, not the creature's), Ori 2026-06-29 (counted wherever it went), Michiko 2005-06-01 (any amount). The rest is played in the engine's tests. No ruling and not obvious: list it for the user, don't decide.

## 5. Findings of the C8e review (`COMPILER-2026-12-23-d1d23a8-review.md`)
1. `CLAUDE.md` still says CI runs on every push and a PR head has two runs: fix with section 6.
2. Archghoul of Thraben: section 3, point 4.
3. The chosen-type guard skips two-faced and adventure cards. The 0.3.58 engine refuses such a card itself; add one two-faced test through the whole pipeline.
4. Gathering Stone, two triggers for one sentence: same result in play. No code change; the text check accepts it by wording or by a list entry.

The report's three engine requests: "chosen type without a choice" is done (0.3.57). The other two (`selfOrAnother` for `dies` and more filters; the checker driving `anyOf` for Loran) are in ruling E10. Update `HANDOFF.md` O-31.

## 6. Less routine (user, 2026-12-23), changed in the files themselves
- **Reports:** one short record per slice: result, deviations, findings, skips. **Rulings are no longer copied into this repo;** the report links the ruling at its commit. Change `CLAUDE.md` where it says to commit it verbatim; keep the old copies.
- **`HANDOFF.md`:** only what the next builder needs; nothing that repeats the report.
- **Session start:** one script that prints one line (heads, state fresh or stale, push dry-run, CI) replaces the checklist in `CLAUDE.md`; read further only if it fails. It uses `git` and `gh api`.
- **GitHub plugin:** take the fallback step and "plugin not needed" out of `CLAUDE.md`. The built-in integration does everything (checked 2026-12-23 23:41 UTC).
- **`tools/prepush.sh`:** drop the full `pytest`; keep regenerating outputs and docs-lint. Builders run the tests of what they changed; CI runs everything (user, 2026-12-23).

## Pass bar and process
- All thirteen supported in every deck that holds them: **Dain 61 → 66/79, Frodo 62 → 64/76, Slow Samurai 51 → 57/73, Vrondiss 53/77**. A card that misses is reported with the checker's reason. The corpus may fall by the cards section 3 refuses: name them.
- C3, C4, C8: one test per shape and per named refusal. Stamp 0.41 (C6). Regenerate `output/v06/`, decks, corpus line, `card-status.tsv`, `batch-02-paste.txt` and the goldens; drop stale triage entries.
- Install .NET first; the report states that no card test skipped the engine checker.
- One build session, two at most, 300k tokens as a ceiling. Few, big steps; quiet output, failures in full. Push, open the PR, stop: no CI watching. Never merge. Out of room: push with a short hand-off note.
- Never commit anything from Forge's files, or personal details: the repo is public.

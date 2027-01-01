# Compiler ruling: "choose one" spells, a chosen player, five small shapes, and 18 cards of known parts

Date: 2027-01-01 · **Builder model: Sonnet. Reviewer model: Sonnet.** One slice, build and review together under $20.
Advances: ROADMAP "Later" 1. No walkthrough. `CHECKLIST.md` applies. Review before it: `COMPILER-2027-01-01-dd6c2b7-review.md`.

**Starts only when** the engine version of `rulings/engine/ENGINE-2027-01-01-modes-players.md` is merged **and** its contract and checker folders are in `relay/`. Read its review first; where the two differ, the review wins. If that version has the modes alone, do what it opens and leave the rest.

**In plain terms:** "Choose one: destroy target artifact; or 3 damage to target creature" and "Target player draws two cards" are read already, and the new engine will take them. Together up to 220 cards, and 18 more that need no engine change. What could go wrong: a card does something its text doesn't say. You need do nothing.

**Hard limits (user, 2026-12-31):** no supported card is lost, games get no slower, bugs the user reports come first. A wrong card is worse than a missing one (C4).

## Counted
| Part | Cards | Needs |
|---|---:|---|
| Modes | 76, of which 6 wait for something else | the pin |
| A chosen player, or you | 98 | the pin, if the engine's last part was reached |
| Five small shapes | 46 | the pin, and a reader for each |
| Known parts | 18 | the compiler alone |

Names of the first two: `notes/group-3-after-groups-cards-2027-01-01.tsv`; of the third: `notes/engine-ask-small-shapes.md`. There is no larger group for the compiler alone: `tools/bucket_rank.py` on 0.3.97 says 62; the other 44 are Exhaust, Boast and Power-up (rules we don't have), wait for the small shapes, or are misread by its crude reader.

## 1. First commit: the pin
Vendor contract, schema and checker; port what changed in `oracle/ManifestOracle.cs.txt`; name every card of the two lists that doesn't come in, and why. A mode's trap: each mode has its own target, described apart (700.2c).

## 2. Second commit: the small shapes the engine took, then the 18
- **Devoid**, if `colors: []` is allowed: the line "Devoid" gives the card no colours; colour identity unchanged.
- "Target white or black creature": one or the other, never both at once (`colors: ["W","B"]` may mean both: ask the manifest).
- The eight "look at the top cards" filters: drop `look_top_filter` for those the manifest takes.
- **The 18**, each tried by hand on the checker of 0.3.97: Devoted Paladin, Githzerai Monk, Luke Cage, Canoptek Spyder (an ability word we don't know); Psionic Blast, Char, Orcish Cannonade ("N damage to any target and M damage to you"); Culling Sun, Granulate ("destroy each ..."); Radiant Strike (an artifact, or a *tapped creature*); Gladiolus Amicitia, Gate to Phyrexia, Kodama of the South Tree, Machine Man, Powerstone Minefield, Security Detail, Skemfar Avenger, Timber Protector.
- **Traps:** an unknown ability word is skipped only before "When", "Whenever" or "At", never before a cost (Exhaust, Boast and Power-up are rules, not words). Canoptek Spyder: an artifact creature, *or* a Vehicle. Security Detail and Gate to Phyrexia have two limits each; one alone is wrong. Char: target gone, no damage to you either (608.2b). Additive Evolution stays unread ("it" is the token).

## 3. One test
Taking `re.I` out of `joined_parts._elsewhere` fails no test today, because two later guards stop the same cards. Test the guard by itself, or drop it.

## Keep the session small
Two commits. Every test file once before the last push, in four processes. **Stopping point:** 150,000 tokens beyond the starting load, about 50 tool calls; then `HANDOFF.md`, push, pull request, stop. The first commit can be merged alone. No command prints more than 60 lines.

## Scripts (`tools/card-play/scripts.json`)
A modal spell with each mode, both modes, and one target gone; a mode whose target isn't there isn't offered; a chosen player who is you and one who isn't; a devoid creature beside "destroy target nonblack creature"; each target description with one that fits and one that fails by a word; Char.

## Done when
Every card of the lists is in or named with its reason, none lost, scripts pass and can fail, every test run once and CI green. The reviewer reads 50 random new cards (seed: the pull request's number) and runs `tools/play_shapes.py`.

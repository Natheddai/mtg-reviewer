# Compiler ruling: every permanent a card describes, then "look at the top cards"

Date: 2027-01-01 · **Builder model: Sonnet. Reviewer model: Sonnet.** One slice, build and review together under $25.
Advances: ROADMAP "Later" 1. No walkthrough. `CHECKLIST.md` applies. Review before it: `COMPILER-2027-01-01-6cb3dc7-review.md`.

**Starts only when** the engine version of `rulings/engine/ENGINE-2027-01-01-groups-proliferate-modes.md` (engine PR 78, 0.3.97, DSL 0.52) is merged **and** its contract and checker folders are in `relay/`. That is "the new engine" below. Read its review first; where the two differ, the review wins.

**In plain terms:** "Destroy all white creatures", "Attacking creatures get +2/+0", "Proliferate": the compiler reads these already and the engine will take them. Moving to that engine brings about 239 cards, near 6,990 in all. About 18 more, like Harald, King of Skemfar, need only the compiler. What could go wrong: the wrong creatures are in the group. You need do nothing.

**Hard limits (user, 2026-12-31):** no supported card is lost, games get no slower, bugs the user reports come first. A wrong card is worse than a missing one (C4).

## Keep the session small
- Two commits, in the order below. **Run every test file once before the last push**, in four processes (`TEST_PART=1/4` to `4/4`), beside the outputs.
- **Stopping point:** 150,000 tokens beyond what was loaded at the start, about **50 tool calls**. Past that: what is left in `HANDOFF.md`, push, open the pull request, stop. The first commit can be merged alone.
- No command prints more than 60 lines.

## 1. First commit: the pin
- Vendor contract, schema 0.52 and checker of the new engine; stamp 0.52.
- **Port the new rule** (`v06.describedGroups`, D133) to our copy of the engine's oracle. The reference is `oracle/ManifestOracle.cs.txt` in the contract (its `diff` with 0.3.96). Asked last; files stamped 0.51 keep their verdicts.
- **The proof:** the 230 names of part "1 groups, proliferate, scry" in `notes/group-3-rest-cards-2027-01-01.tsv`. The engine's builder counts 227 of them on 0.3.97, and 12 others: Cosmotronic Wave, Hazardous Blast, Pyrophobia, Echoverse Fulcrum, Oracle's Insight, Witches' Eye, Imodane's Recruiter, and five only the checker stopped (HANDOFF O-39). Name every difference and its reason. The 56 `modes` stay out.
- **The traps, each with a test on the compiled data:**
  - **misread today: "Other creatures you control" after something named just before** means other than *that*, not other than the source: Exhilarating Elocution (other than the target) and In Oketra's Name (other than Zombies). The guard in `joined_parts._elsewhere` looks for a small-letter "other", so "Other" at the start of a sentence slips by; made blind to capitals (tried) it stops the first card, and the second still gets in by another reader: close both. Only these two have it, of all supported and waiting cards. They stay unread. "Other" in a permanent's own trigger (Rumbleweed) is right;
  - "creatures you control", "creatures your opponents control", "each creature" and "attacking creatures" (everyone's) are different groups;
  - both effects of one sentence name the same group, word for word;
  - "can't block this turn" on a group holds for creatures that arrive later (611.2c): the engine sees to it.

## 2. Second commit: "Look at the top five cards of your library. You may reveal an Elf card ..."
Tried: **18 more cards** pass when only the printed description is swapped for one we read. They are Boromir, Gondor's Hope; Boughside Wanderers; Bucky Barnes, Eager Ally; Definitely Not a Turtle; Dragonologist; Eclipsed Boggart, Elf, Flamekin, Kithkin and Merrow; Frontier Seeker; Guru Pathik; Harald, King of Skemfar; Master Piandao; Skalla Wolf; Staunch Crewmate; Tezzeret's Gatebreaker; Wandering Mind.
- Lists of types and subtypes ("an Elf, Swamp, or Forest card", "a Human or artifact card"), a color, "noncreature, nonland", "permanent". First ask the manifest, position `looked`, which fields it takes; the rest is an ask in the report.
- Only "the rest on the bottom ... in a random order". "In any order" and "into your graveyard" are other rules: unread.
- In a spell or behind a cost (about 12: Commune with Spirits) only if the manifest takes them as it is.

## Scripts (`tools/card-play/scripts.json`)
One card each, with a board where one permanent fits and one fails by a single word: destroy all of a color, with an indestructible one; attacking creatures get a bonus, one that doesn't attack gets none; a counter on each other creature, the source gets none; one that arrives after "get +1/+1" gets nothing, after "can't block" it can't block; tap or untap a group; damage to each creature with flying; proliferate from a spell and a trigger; scry from an ability; a look that finds a fitting card, one that finds none, and "may" answered no.

## Done when
At least 6,970 cards supported (say why if not), none lost, scripts pass and can fail, every test run once and CI green. The reviewer reads 50 random new cards (seed: the pull request's number) and plays them: `notes/probes-abilities/`, `tools/play_shapes.py`.

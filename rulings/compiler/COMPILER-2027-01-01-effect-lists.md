# Compiler ruling: two or three effects in one ability, and the last known parts

Date: 2027-01-01 · **Builder model: Sonnet. Reviewer model: Sonnet.** One slice, build and review together under $25.
Advances: ROADMAP "Later" 1. No walkthrough. `CHECKLIST.md` applies. Review before it: `COMPILER-2027-01-01-004890f-review.md`.

**Starts only when** the engine version of `rulings/engine/ENGINE-2027-01-01-effect-lists.md` (DSL 0.51) is merged **and** its contract and checker folders are in `relay/`. That is "the new engine" below. Read its review first.

**In plain terms:** "Destroy target artifact. You gain 3 life", "Target creature gets +2/+2 and gains flying", "Draw a card, then discard a card": the compiler reads these already and the engine will take them. Moving to that engine brings about 293 cards, near 6,700 in all. 23 more, like Su-Chi and Priest of Gix, need only the compiler. What could go wrong: the second half hits the wrong permanent. Nothing is needed from you.

**Hard limits (user, 2026-12-31):** no supported card is lost, games get no slower, bugs the user reports come first. A wrong card is worse than a missing one (C4).

## Keep the session small
- Two commits, in the order below. **Run every test file once before the first push**, split over four processes. Run the tests and the outputs side by side: the last build mostly waited.
- **Stopping point:** 150,000 tokens beyond what was loaded at the start, about **50 tool calls**. Past that, at the next push: what is left in `HANDOFF.md`, push, open the pull request as a draft if it isn't open, report, stop.
- No command prints more than 60 lines or 200 characters a line. Never search the engine's source.

## 1. First commit: the pin
- **GitHub's Python 3.10 job took 38 of its 40 minutes** (29 at PR 43, `test_card_play.py` alone about 7). Split its tests over processes or jobs, none dropped, or the next run is cut off.
- Vendor contract, schema 0.51 and checker of the new engine; stamp 0.51.
- **Port the new rule** to our copy of the engine's oracle. The reference is `oracle/ManifestOracle.cs.txt` in the contract (read only its `diff` with 0.3.95). It is asked last: an older rule that takes the shape still takes it. A file stamped 0.50 keeps its verdicts.
- **The proof:** `notes/effect-list-cards-2027-01-01.tsv`, 349 names with their part. The engine's reviewer counts 293 on 0.3.96 (before its merge): not the 53 `modes`, nor Cosmotronic Wave, Hazardous Blast and Pyrophobia. Name every difference, both ways, with the reason.
- **The traps, each with a test on the compiled data:**
  - **misread today: Fearless Fledgling** ("put a +1/+1 counter on this creature. It gains flying", when a land enters): `_subject` gives flying to the land. After an effect on the source, "it" is the source. All cards searched: no other has it. Mend it, tested both ways;
  - both effects name the **same** target, word for word; "it", "that creature" and "its controller" after the first effect point at that target, or the card stays unread;
  - "You may A. If you do, B" stays `optional` and `ifYouDid`; "You may A and B" stays refused;
  - "then" with a second target, or "another target", is refused;
  - a list whose order is not the printed one is a mismatch for the text check.

## 2. Second commit: known parts that are still unread
`notes/known-parts-left-2027-01-01.tsv`: 23 cards, tried on the 0.3.94 checker, two not in full (marked). Mana from a trigger uses the stack (605.1b).
- **A name before an ability** ("Leap of Faith - {3}: ...", with a long dash) has no rules meaning (207.2c, 207.2d) **unless it is a keyword**: Boast, Exhaust, Power-up, Channel, Forecast and the like add a rule and stay unread. Take listed names only; a test for each side.
- "Whenever enchanted creature attacks, **it** deals 2 damage": the creature deals it, not the Aura.
- Small, from the review: two guards of `joined_parts.py` fail no test when removed: the one on "graveyard" and "card" in `_MOVED`, and "activated only" for the host's bonus. A test for each, or take it out and say what stands behind it.

## Not in this slice
Tried and refused, so engine asks (`notes/more-cards-ranking-2026-12-31.md`): Mortal Wound, "unless you control a planeswalker" (10 lands), Exorcise.

## Scripts (`tools/card-play/scripts.json`)
One card each, with unequal numbers and one point that differs: destroy, then gain life, and the same with the target gone (neither happens, 608.2b); +N/+N and a keyword on one target, in a spell, a trigger and an activated ability; "power 2 or less gets +2/+2 and gains flying" (the second effect doesn't ask again, 608.2c); each opponent loses life and you gain as much; draw, then discard; a snow land found as a basic; an Equipment that attaches itself, both answers; Su-Chi; "it deals damage" with a lifelink creature.

## Done when
At least 6,650 cards supported (say why if not), none lost, scripts pass and can fail, every test run once and CI green. The reviewer reads 50 random new cards (seed: the pull request's number) and plays them: `notes/probes-abilities/` (`returns.py.txt` is the newest), `tools/play_shapes.py`.

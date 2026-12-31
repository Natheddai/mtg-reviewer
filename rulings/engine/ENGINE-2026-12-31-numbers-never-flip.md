# Engine ruling: numbers never flip

Date: 2026-12-31 · **Builder model: Opus. Reviewer model: Opus** (changes arithmetic inside replacement and layers, START §10.1). One build session and one review session. No walkthrough: arithmetic only; if a fix needs more than that in a walkthrough area, stop and report.
Advances: Sir's "huge numbers" list, step 0 (ROADMAP, "Huge numbers"). Runs at the same time as `PLAY-2026-12-31-fixes-before-friends.md`, after restricted mana is merged.

**In plain terms:** a huge life total, damage or counter pile stops at a ceiling instead of turning negative. Cost: one build and one review. What could go wrong: one sum is missed. Nothing is needed from you.

## The fault (checked by reading code at `563cf1b`, not run)
These numbers are 32-bit and unchecked. `Engine.cs` computes `p.Life + amount`, and `Events.cs` applies damage, lifelink and life loss the same way. 2,147,483,646 + 3 becomes negative, and 704.5a then loses the game. Damage, counters, commander damage and mana piles add the same way; LINQ `Sum` over them throws instead.

## Goal
**Ceiling: 1,000,000,000**, and −1,000,000,000 below (life and computed power/toughness can be negative). Exact up to it, then held there.
**How (Sir, 2026-12-31):** do every sum and multiplication in a wider number type first (64-bit), then stop the result at the ceiling, so nothing can flip on the way. A product or a long chain must not overflow the wider type either: stop at each step.
Why this number: everything stays 32-bit, so events, logs and `PlayerApi` types do not change; two values at the ceiling still add without overflow; it is far past any real game.
Stopping there is a departure from the CR, which sets no maximum: record it in `DECISIONS.md`.

## Done when
- One module does every add and multiply that way; no unchecked sum or product of these values remains. The report lists the places found and how they were searched.
- Edge tests (at ceiling − 1 and ceiling, both signs where it applies), each replaying from its log:
  - life gain, life loss, lifelink, the Second Opinion case (704.5a);
  - damage marked (704.5g) and damage doubled or added to by replacement;
  - commander damage (903.10a: still 21 loses) and poison (704.5c);
  - +1/+1, named and loyalty counters; power and toughness from base, counters and several pumps (613.4);
  - each mana colour and the pool's total;
  - computed amounts (count × times + plus), including the number of tokens to create;
  - **doubling effects**, several stacked (Sir);
  - **"damage equal to" effects**, reading a value near the ceiling (Sir);
  - **adding up power** over many creatures (Sir);
  - the combat preview.
- Fuzz games at the old seeds give the same logs as before.
- `PlayerApi` types unchanged.

## Hard limits
- Checklist: `notes/engine-slice-checklist.md`. No new cards, no schema change.
- **No token grouping.** Making very many token objects is as slow as today; say in the report where it stops being usable (measure 1,000 and 10,000).
- R-11 (card-file literals) stays parked unless a literal can pass the ceiling through the compiler.

## Readings for the user
None. Sir set the ceiling on 2026-12-31: one billion.

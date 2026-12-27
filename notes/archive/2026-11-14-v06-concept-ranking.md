# v0.6 concept ranking (2026-11-14), moved from the claude.ai Project on 2026-11-26

Source: 1,260 unparseable sentence templates from 3 own decks + 11 precons (779 unparseable cards), each tagged with concepts from a fixed ~60-tag list by a bulk AI (perchance), checked by the reviewer: format 100% clean; ~90%+ of spot-checked lines correct (63 lines read); two independent runs of batches 01/03 agreed (mean tag overlap 0.89 / 0.82). Advisory only: used to rank, never to compile a card.

## Finding
Cards need a median of **6 concepts** each. The blockers are general building blocks, not individual keywords. Top demand (cards needing it, of 779): filter-type 400, filter-controller 369, target 284, activated 282, cost-mana 244, count-variable 223, condition 182, triggered-etb 154, cost-tap 147, filter-subtype 117, replacement 116, draw 115, token-create 115, static 104, attach 97, mana-add 94.

## Greedy unlock curve (concepts present → cards fully covered, all / own decks)
10 → 24 / 4 · 15 → 53 / 14 · 20 → 85 / 19 · 30 → 153 / 33 · 40 → 299 / 67 · 45 → 351 / 79 · 50 → 392 / 103 · 60 → 448 / 112.
Upper bound: assumes concepts compose freely and that the parser can read every sentence whose concepts exist.

## Implications (reviewer)
1. v0.6 should be **compositional**: general selectors (type / subtype / controller / stat), targets, conditions, counts, costs (mana / tap / sacrifice), generic activated abilities, replacement ("enters tapped / with counters"), attach. Not keyword-by-keyword.
2. Many top concepts (damage, draw, targets, ETB triggers) already exist in the engine; those cards fail in the **compiler's parser**, not the engine. Hand-written regex patterns cannot keep up with compositional text. The compiler's LLM-translation stage (currently a stub) becomes the main parser once the DSL is compositional (decide after v0.6; Second Opinion first).
3. Equip/attach remains the biggest single unlock for the own decks (attach 97 cards, keyword:equip 62).

Data: reviewer scratch `tagjob/ranking.json`, `templates.json`, tags-01..13.

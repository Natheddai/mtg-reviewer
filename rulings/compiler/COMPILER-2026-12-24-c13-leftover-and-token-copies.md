# Compiler ruling C13: the left-over cards and token copies

Date: 2026-12-24 · **Builder model: Sonnet. Reviewer model: Sonnet.** One build session and one review session.
Advances: ROADMAP milestone 3. Base: compiler `main` after C12. No walkthrough (compiler only).

**In plain terms:** teaches the compiler up to eight more cards from your decks (nine deck lines) after the engine can play them. Cost: one build and one review. What could go wrong: a card that loads but does nothing, or does too much. Nothing is needed from you.

## Waits for
Do not start until **C12 is merged** and `relay/` holds `engine-contract-` and `engine-checkcard-<version>/` for the engine that has **Left-over cards 2 and 3** (Duet; expected 0.3.69, not promised). Pin the newest pair in `relay/`. **Token copies** (expected 0.3.70): include them if relayed when you start; if not, leave them out and say so. They go in the next compiler slice.

## Cards
Rules and readings are the engine rulings' (`rulings/engine/`, `ENGINE-2026-12-24-left-over-cards.md` and `-token-copies.md`, and the rows they point to). Don't re-decide them.

| Engine slice | Card (decks) | Risk to check |
|---|---|---|
| Left-over 2 | **Klauth, Unrivaled Ancient** (V) | mix of colours; mana only for spells; kept until end of turn |
| Left-over 2 | **Crucible of the Spirit Dragon** (V) | X counters removed as a cost; mana only for Dragon spells and Dragon abilities |
| Left-over 2 | **Konda's Banner** (S) | attaches to legendary only; colour and creature-type bonuses are separate and stack |
| Left-over 3 | **Depala, Pilot Exemplar** (D) | pay {X} when tapped; only Dwarf and Vehicle cards are taken; both bonuses |
| Left-over 3 | **Banner of Kinship** (S) | counters counted as it enters, for the chosen type only |
| Left-over 3 | **Mystic Forge** (F) | artifact or colourless spells only; no flashback from the top; the top card is seen by its controller only |
| Token copies | **Helm of the Host** (D, F) | copy isn't legendary; its haste is not part of what is copied |
| Token copies | **Cadric, Soul Kindler** (D) | sacrifice at the next end step; no legend rule for your tokens only |

## Check against the real relay before writing any reader
1. The engine review records for those versions: what was built, what was dropped, and under which names. Where a row above was dropped, drop the card here.
2. The manifest and schema of the pinned version: the DSL version (v0.45 or later) and each new word, node and target word. Read them; don't guess from the engine ruling.
3. For each card, hand-write its whole DSL and run the pinned checker. A card the checker refuses stays unsupported: name the missing shape in the report (C3, C4).
4. Passing the checker does not show the effect happens. Each supported card gets a card-play script that fails with any one ability removed (`tools/play_cards.py --mutants`), and for each risk above a check that can fail.
5. A new target word or selector can change older cards: compare `card-status.tsv` before and after, and explain every card that changed.

## Done when
Every card above that the relay supports compiles as fully supported, with no card lost, the deck and corpus lines reported (was → now), decks published, CI green. Otherwise the repo's `CLAUDE.md` and `docs/WORKING.md` as usual; don't repeat their checks here.

## Readings for Sir
None new. Each case is settled by a rule number, a Wizards ruling, or a reading you already agreed.

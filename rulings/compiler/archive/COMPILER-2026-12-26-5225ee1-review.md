# Review: compiler PR 33, C17, Chaos Dragon and planeswalker permanent cards (head `5225ee1`, merge `a84f7a0`)
Reviewer: Sonnet. Verdict: **approved**. CI on the head: test 3.10/3.13, corpus-line, lint all success.

Numbers: decks **Dain 76/79, Frodo 76/76, Samurai 72/73, Vrondiss 76→77/77** (301/305). Corpus **4501→4522**/32502, precon 174→175/652, own 275→276/280. No supported card lost (Battle-Mad Ronin and Hulk, Always Angry change status but were not supported before).

## Checked
- The diff against the ruling and the engine ruling `ENGINE-2026-12-26-chaos-dragon-wording.md`; schema 0.48→0.49 only adds.
- All 20 gained non-deck cards: compiled JSON against oracle text, then each played on the vendored engine with a temporary script: each must attack as its text says. All pass.
- `tools/play_cards.py` for Chaos Dragon, Dundoolin Weaver, Elvish Regrower, Golgari Findbroker: pass, and with `--mutants`. `tests/test_attack_duty.py`: 21 pass.
- Planeswalker added to "permanent card": the one other such list in the compiler already had it.

## Findings
1. CI `lint` was red on `f1bc796` (HANDOFF.md open items over budget). Fixed by a builder in `5225ee1`, HANDOFF.md only.
2. **Engine ask (a later engine slice): the card checker fails Battle-Mad Ronin.** Its "blocks" drive (`src/MtgEngine.Tests/CheckCard.cs`, `BlockedCombat`/`MeetInCombat`) cannot set up a block by a creature that must attack: it attacked earlier and is still tapped. In a played game on 0.3.80 the card blocks and bushido works, so this is a checker fault, not a rules fault.

No Magic reading without an official ruling.

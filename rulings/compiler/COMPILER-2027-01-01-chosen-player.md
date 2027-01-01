# Compiler ruling: a chosen player, and the small shapes

Date: 2027-01-01 · **Builder model: Sonnet. Reviewer model: Sonnet.** One slice, build and review together under $20.
Advances: ROADMAP "Later" 1. No walkthrough. `CHECKLIST.md` applies. Review before it: `COMPILER-2027-01-01-63a211f-review.md`.

**Starts when** the engine version of `ENGINE-2027-01-01-chosen-player-small-shapes.md` is merged and in `relay/`, and the credit allows it. Read its review first; where the two differ, the review wins.

**In plain terms:** "target player draws two cards" and "target opponent discards a card" are read already, and the new engine takes them: up to 96 cards. Then the small wordings it took, up to about 60 more. What could go wrong: the wrong player draws, discards or chooses. You need do nothing.

**Hard limits (user, 2026-12-31):** no supported card is lost, games get no slower, bugs the user reports come first. A wrong card is worse than a missing one (C4).

## 1. First commit: the pin
Vendor contract, schema and checker; port what changed in `oracle/ManifestOracle.cs.txt`. Names: part "2 a chosen player, you" of `notes/group-3-after-modes-cards-2027-01-01.tsv`. All but one are read by `63a211f` and stop at the manifest. Name every one that doesn't come in, and why.
**Traps:** "target player" and "target opponent" are different targets; "that player" or "they" in a second effect is the one chosen, never a second target; "at random" and "you choose" stay unread (701.9b).

## 2. Second commit: the small shapes
Those the engine took, by the numbers of `notes/engine-ask-small-shapes.md`; the cards are named there. A devoid card is printed with no colour and keeps its colour identity (903.4). "Target white or black creature": one of the two is enough.

## 3. One test
The guard on "he" and "she" in `joined_parts._subject` can be taken out and no test fails. Test it by itself, or drop it.

## Keep the session small
Two commits. Every test file once before the last push, in four processes. **Stopping point:** 150,000 tokens beyond the starting load, about 50 tool calls; then `HANDOFF.md`, push, pull request, stop. The first commit can be merged alone. No command prints more than 60 lines.

## Scripts (`tools/card-play/scripts.json`)
A draw, a discard, a life loss and damage on a chosen player, each in the kind of ability that is new; with three players, the one not chosen is unchanged; the one who discards picks the card; each small shape with one that fits and one that fails by a word.

## Done when
Every card of the lists is in or named with its reason, none lost, scripts pass and can fail, every test run once and CI green. The reviewer reads 50 random new cards (seed: the pull request's number) and runs `tools/play_shapes.py`.

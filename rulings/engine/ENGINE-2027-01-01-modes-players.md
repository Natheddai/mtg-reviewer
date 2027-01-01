# Engine ruling: each mode of a "choose one" spell, then effects on a chosen player

Date: 2027-01-01 · **Built, reviewed and merged by Duet, Opus** (DSL schema). One build session ($10 to $15), one review. No walkthrough: modes and discards exist, no new decision type. If one is needed, stop and report.
**Closed by PR 79 (0.3.98):** points 1 to 3 are merged. Point 4 and the last part are now `ENGINE-2027-01-01-chosen-player-small-shapes.md`.
Advances: ROADMAP "Later" 1; the rest of group 3 of `notes/more-cards-ranking-2026-12-31.md`.

**In plain terms:** a card like "Choose one: destroy target artifact; or 3 damage to target creature" is refused today, though each half works as a card of its own. After this, each half may be any effect the engine has. Then "target player draws two cards" and "target opponent discards a card" work in every kind of ability. Up to 76 cards, then 98. What could go wrong: a wrong choice is offered, or the second half is lost when the first one's target is gone. Nothing is needed from you.

## Counted
421 cards the compiler reads are refused by engine 0.3.97; each part of each was tried alone on the loader (`notes/probes-groups/`, probe G). A card stands in the first part that finishes it: `notes/group-3-after-groups-cards-2027-01-01.tsv`.

| Part | Cards | Slice |
|---|---:|---|
| Modes: 64 modal spells, and small ones beside them | 76 | this one, first |
| A chosen player, or you (draw, discard, life, damage) | 98 | this one, last part |
| A card in a graveyard to hand or battlefield | 70 | the next |
| Each player, each opponent (24 of 36 are discards) | 36 | the next |
| A colour in "whenever a red spell is cast", mana, a counterspell in an ability | 36 | the next |
| The rest, in small kinds | 105 | later |

Six of the 76 wait on something else (three battles, `{S}`, a graveyard card, Cyclopean Snare): leave them.

## First: modes
1. **A mode takes what a spell takes**: one described target (D127), a described group, proliferate (D133) and a list of two or three effects (D132). `IsDescribed` and `IsComposed` in `DslV06.cs` stop at `_asMode`; let a mode ask them last, after the shapes it has (I13). The manifest says it once (I12).
2. 46 are "choose one" of two, 11 of three, 7 "choose one or both". Spells only; modal triggers are group 4's.
3. **Small:** `createToken` in a list takes the token's `abilities` (Clue and Food as the compiler writes them): Root Out, Foul Play, Food Coma, Fell the Pheasant, Callous Inspector, Humble the Brute.
4. **Five small shapes, 46 cards:** `notes/engine-ask-small-shapes.md` (added by compiler PR 46's review). After the modes, before the chosen player; take those that are a row in a table, leave the others.

**The rules, and the traps**
- **700.2a:** a mode whose target isn't there can't be chosen; with no mode left the spell can't be cast.
- **700.2c, 601.2c:** each mode has its own target. With both modes of Winterflame chosen, the two targets are described apart and may be the same creature.
- **608.2b:** one of two targets gone: only that mode does nothing. Both gone: the spell doesn't resolve, and a mode without a target doesn't happen either.
- **608.2c, 704.3:** modes happen in printed order; state-based actions come after the whole spell.
- "One sentence, one set" (D133 (3)) holds inside a mode, never across two. A copy has the same modes (707.10).

## Last part, only if it is reached before 100,000 tokens: a chosen player
`draw`, `discard`, `gainLife`, `loseLife`, `damage` on `{"of":"player","mode":"target"}` (controller any or opponent), and `discard` and `draw` on yourself where a place lacks them; `damage` to "any target" and to "target player or planeswalker" where a place lacks it. Rows in the same tables, in all three kinds of ability, in lists and in modes.
- **701.9b:** the player who discards chooses, unless the card says "at random" (refuse that, and "discards a card you choose"). With fewer cards they discard what they have.
- A list's second effect may be about that same player ("Target player draws two cards and loses 2 life"): one target, chosen once.
- A player who has left or can't be targeted any more: nothing happens (608.2b).

## Format number
The compiler has pinned 0.3.97 (PR 46), so 0.52 is frozen and this slice cuts **v0.53**. **A new schema file needs its own number in its `schemaVersion` pattern** (missed in 0.3.97): before pushing, run `tools/schema-conformance/validate.py` as the `surface` job of `ci.yml` does.

## Where to stop
Done: open the pull request and stop. **At 150,000 tokens of context beyond the starting load:** finish the test you are on, write `HANDOFF.md` (what is left), push, open the pull request, stop. Modes can be merged alone. Version lists, schema and log readers change **before** the whole suite and the 1,000 games, which run **once**, at the end.

## Done when
- Real cards: Abrade, Fever Charm (three modes), Winterflame (one and both modes, each target gone, both gone), Tyrant's Scorn, a mode with a group (Slagstorm) and one with two effects. With the last part: one card for each effect and place, and a list about one player.
- A mode without a legal target isn't offered; an ablation that lets one lost target stop the whole spell fails by name.
- `check-card` plays every mode of each card. Stack preview and an imagined game take them without a new case.
- The supported cards load to the same definitions as before (probe M does it in seconds). Seeds 0 to 999: the same logs for the same cards.
- Contract, checker and player folders in `dist/`; `docs/CODE_MAP.md` made again **after the last code change**.

## Hard limits
Checklist: `notes/engine-slice-checklist.md`. No per-card code. No supported card lost, games no slower.

## After this
Graveyard cards (70), each player (36) and the small ones (36), 142 cards; the ruling is written by this slice's reviewer. Then `notes/engine-ask-price-facts.md`, then group 4's rest (366).

## Readings for the user
None.

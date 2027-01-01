# Compiler ruling: Auras, cycling, group bonuses, prowess and exalted

Date: 2026-12-31 · **Builder model: Sonnet. Reviewer model: Sonnet.** One slice, one session. After `COMPILER-2026-12-31-combine-known-parts.md`.
Advances: ROADMAP "Later" 1, group 2 of `notes/more-cards-ranking-2026-12-31.md`. No walkthrough. `CHECKLIST.md` applies.

**In plain terms:** five common kinds of card the engine already plays and the compiler doesn't read. About 380 cards, 5,300 or more in all. What could go wrong: an Aura that gives its bonus to the wrong creature, or a "Slivers" bonus that reaches too few or too many players. Nothing is needed from you.

**Hard limits (user, 2026-12-31):** no supported card is lost, games get no slower, bugs the user reports come first. A wrong card is worse than a missing one (C4).

## The forms (each passed the 0.3.86 checker, hand-written)
| Kind | Cards | Written as | Watch |
|---|---:|---|---|
| **Auras:** "Enchanted creature gets +2/+2", "has flying", both, "can't attack or block", "can't be blocked" | about 140 | `enchant` with its selector; statics on `{"of": "permanent", "relation": "host"}`; `cant_attack`, `cant_block`, `cant_be_blocked` | the printed "Enchant" line decides what it may enchant (303.4a): "creature you control", "artifact", "land" are not "creature". -N/-N may kill the host. A creature's own ability granted in quotes only if the manifest takes it |
| **Cycling, [type]cycling, basic landcycling** | about 118 | an activated ability, `zone: hand`, cost mana and discard this card; draw, or search, reveal, to hand, shuffle (702.29a, 702.29e) | mana costs only. "When you cycle this card" and any card that asks about cycling: refuse (702.29c-d). Swampcycling finds any card with the subtype |
| **Group bonuses:** "Creatures you control have haste", "Other Elves you control get +1/+1", "All Slivers have ..." | about 59 | `modifyPT`, `grantKeyword` with `affected` | "all" and "each" reach every player's, "you control" yours; "other" leaves out the source; a type name without "creature" is a permanent of that type |
| **Prowess** | 36 | written out: whenever you cast a noncreature spell, +1/+1 until end of turn (702.108a) | two instances trigger twice (702.108b); a card that grants or counts prowess: refuse |
| **Exalted** | 24 | written out: a creature you control attacks alone, that creature gets +1/+1 (702.83a) | the attacker gets it, not the source; each instance triggers |
| **Modal spells** whose every mode is now readable | 9 or more | `spell.modes` | "one or both" is 1 to 2; one unread mode refuses the card |

Expected names: `notes/more-cards-candidates-2026-12-31.tsv`, slices `auras-cycling-groups` and `both`. A guide, not a target.

## Since the slice before (its review: `COMPILER-2026-12-31-3a82d78-review.md`)
- `joined_parts.py` reads a card line by line with the older readers. Put the new readers among those, and a card with an Aura or cycling line and a joined line is read too.
- Modes don't reach the joined reader (`choices.read_text` gets `_parse_text`). Let them, if no supported card changes.
- Text check, two blind spots to close, a test each: "can't block / attack / be blocked this turn" written without an end, and a discard-this-card cost without `zone: hand` (cycling needs it).
- The engine's checker never uses a creature's or a land's own activated ability. Play one card for each target description that is new in an activated ability.

- **21 cards come back with the re-pin** to the engine version that holds the repair (first commit of the loop slice; O-38). If its contract and checker are in `relay/` when you start, re-pin first and delete the refusal. Otherwise stay on 0.3.86 and leave the 21 out.

## Known engine refusals: report with counts, don't work around
"Creatures your opponents control get -1/-0" (the checker's helper isn't reached), a group described by keyword, colour or "attacking", an Aura that taps or takes control of its host, "doesn't untap".

Prowess, exalted and cycling are written out because no supported card yet asks whether a card has them. Record that in `DESIGN_NOTE.md` with this condition: the first card that asks needs the real keyword in the engine.

## Checked by
- **Tests:** each form with unequal numbers, and each refusal in the table.
- **Play scripts,** at least one per kind, each able to fail: an Aura on an opponent's creature and one that leaves with its host; cycling and landcycling from hand, not from the battlefield; a group bonus with an opponent's creature of that type in play, once with "you control" and once with "all"; prowess with a creature spell and a noncreature one; exalted with one attacker and with two.
- **The reviewer** runs `tools/play_shapes.py` and reads 50 random new cards against their printed text, as in the slice before. With those, the user's 100 are done; the record names all 100 and what was found.

## Done when
Supported cards are at least 5,000 (say why if not), none is lost or changed, the scripts pass, and CI is green.

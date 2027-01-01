# Engine ruling: one effect on any permanent a card can describe

Date: 2027-01-01 · **Built, reviewed and merged by Duet, Opus** (DSL schema). One build session, one review session, under $25 together. No walkthrough: nothing here pays, replaces, copies, pauses or asks a new kind of question (START §10.5).
Advances: ROADMAP "Later" 1; first part of group 3 in `notes/more-cards-ranking-2026-12-31.md`.

**In plain terms:** the engine can destroy a creature, and it can find "a nonland permanent", but it takes the two together only where someone once listed the pair. After this it does so everywhere: "destroy target artifact or enchantment", "untap target land", "target attacking creature gets +2/+0", in a spell, a trigger or an ability. Up to 347 cards the compiler reads already work at its next re-pin. What could go wrong: a target offered that the card doesn't allow. Nothing is needed from you.

## What it does
**One table** (effect, place, target) replaces the lists for these effects: `destroy`, `tap`, `untap`, `moveZone` to hand or exile, `pump`, `grantKeyword`, `addCounters` (+1/+1), `damage`.
- **Places:** a spell, a triggered ability, an activated ability, with one effect.
- **Targets:** one chosen permanent by any selector field that position `target` knows, alone or together: types, `anyTypes`, `anyOf`, subtypes, colours, keywords, `state` (tapped, attacking, blocking), `stats`, `other`, controller, and each `not…`. Or this permanent itself (`self`).
- **New there:** `token`, and `notColors` ("nonblack"; a colourless creature is nonblack, 105.2c). About 80 cards name such a target; the compiler reads them next.
- `optional`, "up to one" and durations go on working where they do today.

Cards (upper bound): `notes/one-effect-any-permanent-cards-2027-01-01.tsv`.

**What is there:** an ability's target already carries a description beside its word (`TargetQuality` with `targetPermanent`, D108; `LegalTargetOptions`, `ValidateTarget`), and `CardDefinition` has the field for a spell. Triggers have their own list (`TriggerTargetAnyFields`), without colours, keywords and states. The load check is the chain of special cases in `DslV06.cs`, case "selector". Put the table before it; delete the cases it covers.

## The rules
- 115.1, 601.2c, 602.2b, 603.3d: only what fits is offered; a trigger with nothing that fits leaves the stack.
- 608.2b: read again as it resolves. A creature that no longer fits (not attacking, other power, lost flying) is an illegal target, and the effect does nothing.
- "Another" is anything but the source. A description reads the permanent as it is now, layers included (613).
- Damage to "player or planeswalker": not here.

## First commit: what the last review left
Findings 1 to 5 of `ENGINE-2027-01-01-2badec1-review.md`. Finding 1 is a tried repair (`notes/payment-plan-trial.diff.txt`); test it against the old way on random boards, and report the time of a round paid by one of 1,000 Treasures.

## Last commit, if there is room: 20 cards the checker stops
`check-card`'s own board has no target or event that fits, or it slips; for the last two the manifest allows what the loader refuses. Ancient Grudge, Bash to Bits, Captivating Unicorn, Chromatic Sphere, Fervent Denial, Kapsho Kitefins, Kor Entanglers, Lossarnach Captain, Makindi Ox, Nebelgast Herald, Neurok Stealthsuit, Omnispell Adept, Orc Sureshot, Ray of Revelation, Rimefur Reindeer, Steel Wrecking Ball, Sword of the Chosen, Wylie Duke, Atiin Hero, Grassland Crusader, Romantic Rendezvous. Mend the checker, never the verdict; a fault of the engine goes in the report.

## Done when
- For each effect in each place: one described target offered, chosen, resolved, and one that stops fitting before it resolves; one creature that doesn't fit never offered. One whole real card for each of the 24 pairs that has one.
- Each field once, with a permanent that fails by that field alone, and two fields together. An ablation that ignores the description fails by name.
- The manifest lists the table, generated (I12). DSL v0.50; files of v0.49 and older load as before (I13).
- `check-card` uses the ability of every new pair on a target that fits beside one that doesn't.
- The 5,012 supported cards: same result as 0.3.90. Seeds 0 to 999: the same logs for the same cards.
- **Speed:** random games as before; an offer with 1,000 tokens in play no slower (equal tokens share the answer, I25).
- Contract, checker and player folders.

## Out of this slice
**The next one** (about 320 more cards): groups ("each attacking creature", 119), players (discard, draw and life for a target or each player, proliferate, 121), cards in a graveyard (47), "player or planeswalker". **Then group 4:** two or three effects in one ability (366), with the held follow-up **modal triggered abilities**. The other held follow-up, **X on a permanent used by its own entry**, comes after group 4, unless a card asks for it. The rest of the schema review goes with group 4.

## Hard limits
Checklist: `notes/engine-slice-checklist.md`. Too big for one session: ship spells and activated abilities first.

## Readings for the user
None.

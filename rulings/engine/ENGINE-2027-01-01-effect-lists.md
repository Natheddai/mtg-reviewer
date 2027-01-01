# Engine ruling: two or three effects in one ability

Date: 2027-01-01 · **Built, reviewed and merged by Duet, Opus** (DSL schema, v0.51). One build session of about $10 to $15, one review session. No walkthrough: no new decision type, no change to replacement, layers, copy, casting or pause/resume. If one is needed, stop and report.
Advances: ROADMAP "Later" 1; group 4 of `notes/more-cards-ranking-2026-12-31.md`, before the rest of group 3: more cards for less.

**In plain terms:** the engine plays "destroy target artifact" and it plays "you gain 3 life", but it takes both in one ability only where someone listed the pair. After this, effects that work alone also work together: "Destroy target artifact. You gain 3 life", "Target creature gets +2/+2 and gains flying", "Each opponent loses 1 life and you gain 1 life". Up to 296 cards the compiler reads already, 349 with the last part. What could go wrong: the second half happens when the target is gone, or is asked of another permanent. Nothing is needed from you.

## What it does
**One rule replaces the lists of pairs:** two or three effects may stand together in a spell, a triggered or an activated ability when **each of them alone is taken in that place** today, and all that choose a target have the **same** target, word for word. It is chosen once.
- Checked: each effect of the 247 cards, alone, is accepted by the 0.3.95 manifest. Three effects at most. No card has two different targets; that stays refused.
- **New place:** `discard` by you in an activated ability, in a list only ("Draw a card, then discard a card"), 34 cards.
- **The supertype Snow** (205.4g), 15 cards: the snow basics and dual lands. No {S} costs.
- As D127 did: the rule is asked last, so a file of v0.50 or older keeps its shape and its log (I13). The manifest says the rule once, generated (I12).

Cards: `notes/effect-list-cards-2027-01-01.tsv` (`part`: list 247, draw then discard 34, snow 15, modes 53).

**Where:** `DslV06.cs`, the effects walk ("a spell's or triggered ability's list of effects", `EffectListShapes`, `ListWordOfEffect`, `sharesTarget`); `DescribedTargets.cs` (`Of` takes one effect only, `Lower`); `MaxEffects` in the tables; the manifest's own reader `ManifestOracle` in the tests; `check-card`.

## The rules, and the traps
- **608.2b:** the target is checked once, as the ability begins to resolve. Gone or no longer fitting: **nothing** happens, the life gain and the card included.
- **608.2c:** in the order written. The later effect is about the same permanent and doesn't ask the description again: "target creature with power 2 or less gets +2/+2 and gains flying" gives flying to a creature that now has power 4.
- **704.3:** state-based actions wait for the whole ability. A creature with lethal damage is still there for the second effect; a player at 0 who then gains life in the same ability doesn't lose.
- **608.2h:** what an effect asks about a permanent that the effect before it destroyed is its last-known information.
- **605.1a:** "{2}, {T}, Sacrifice: Add {U}{B}. Draw a card" moves a card from a library, so it isn't a mana ability: it uses the stack and isn't offered during a payment (`EffectMovesLibraryCard`).
- "You may" before the list, `ifYouDid` and `unless` stay where they are taken today, not wider.

## First commit
From `ENGINE-2027-01-01-53f195c-review.md`: `PLAYER_API.md` §4zj says that a permanent which turns over, or becomes a copy, isn't told. One line.

## Last part, only if it is reached before 100,000 tokens
**Modes:** the same rule inside each mode of a modal spell, and the described targets of D127 there (53 cards, like Abrade). Each mode has its own target (700.2, 601.2c). Otherwise it opens the next slice.

## Where to stop
- **Done:** open the pull request and stop.
- **At 150,000 tokens of context:** finish the test you are on, write `HANDOFF.md` (what is left), push, open the pull request, stop. Spells first, then triggers, then activated abilities: each can be merged alone.
- The lists that name the version, the schema and the log's readers are changed **before** the whole suite and the 1,000 games, which run **once**, at the end.

## Done when
- Real cards, one each: destroy and gain life, with the target gone (nothing happens); +N/+N and a keyword on one target, in each of the three places; the power trap above; drain with a player at 1 life; untap, pump and keyword; damage and scry; draw then discard, activated; an Egg; a snow land that a card asking for a basic finds.
- Two different targets refused, with the reason; an ablation that checks the target again between the effects fails by name.
- `check-card` plays every effect of a list and looks at each result.
- The preview (D131), an imagined game and a loop play such an ability without a new case; `stack-preview-games` on 50 seeds.
- The supported cards (6,211 or the newest count): the same result as 0.3.95. Seeds 0 to 999: the same logs for the same cards.
- Contract, checker and player folders in `dist/`. DSL v0.51.

## Hard limits
Checklist: `notes/engine-slice-checklist.md`. No per-card code. No supported card lost, games no slower.

## Readings for the user
None.

# Engine ruling: effects on a chosen player, then the small shapes

Date: 2027-01-01 · **Built, reviewed and merged by Duet, Opus** (DSL schema). One build session ($10 to $15), one review. No walkthrough: discards and targets exist, no new decision type. If one is needed, stop and report.
Advances: ROADMAP "Later" 1; the rest of group 3. What `ENGINE-2027-01-01-modes-players.md` left; its modes are merged (0.3.98, PR 79, D134).

**In plain terms:** "target player draws two cards" and "target opponent discards a card" work in every kind of ability, and some small wordings are taken. Up to 96 cards, then about 60. What could go wrong: the wrong player chooses, or a card's second half hits someone else. Nothing is needed from you.

## Starts when
The credit allows it, build and review together (user, 2026-12-31). It waits for nothing else: the compiler is on 0.3.98.

## First: a chosen player (96 cards)
Names: part "2 a chosen player, you" of `notes/group-3-after-modes-cards-2027-01-01.tsv`.
`draw`, `discard`, `gainLife`, `loseLife`, `damage` on `{"of":"player","mode":"target"}` (controller any or opponent), and `discard` and `draw` on yourself where a place lacks them; `damage` to "any target" and to "target player or planeswalker" where a place lacks it. Rows in the same tables, in all three kinds of ability, in lists (D132) and in modes: a mode asks the tables by itself since D134, so nothing is listed for it.
- **701.9b:** the player who discards chooses, unless the card says "at random" (refuse that, and "discards a card you choose"). With fewer cards they discard what they have.
- A list's second effect may be about that same player ("Target player draws two cards and loses 2 life"): one target, chosen once.
- A player who has left or can't be targeted any more: nothing happens (608.2b).

## Then: the small shapes (46 cards, and 14 or so)
`notes/engine-ask-small-shapes.md`, 1 to 5 first. Then 6 to 9, new from compiler PR 47: Powerstone Minefield's (up to 9 cards), Canoptek Spyder's, Security Detail's and Gate to Phyrexia's (up to 4). Take those that are a row in a table, leave the others and say which.

**Last, if there is room: 10, the checker's own board** (28 cards, Skemfar Avenger among them). It changes no rule of play. Otherwise it goes to the next slice.

## Carried from the review of 0.3.98
If you touch `V06Checker.Older`: no test notices when a mode is judged without v0.52's words (`older._minor`). One case for it.

## Format number
v0.53 is frozen (compiler PR 47 pins it). Cut **v0.54**, with its own number in the schema's `schemaVersion` pattern. Before pushing run `tools/schema-conformance/validate.py` as `ci.yml` does.

## Where to stop
Done: open the pull request and stop. **At 150,000 tokens of context beyond the starting load:** finish the test you are on, write `HANDOFF.md` (what is left), push, open the pull request, stop. The players can be merged alone. Version lists, schema and log readers change **before** the whole suite and the 1,000 games, which run **once**, at the end.

## Done when
- Real cards: one for each effect and each of the three places, a list about one player, a mode about a player, one card for each small shape taken.
- The discarding player is asked, not the caster; with two players to choose from, each can be chosen; an ablation that asks the caster fails by name.
- The supported cards load to the same definitions as before (probe M in `notes/probes-groups/`, seconds). Seeds 0 to 999: the same logs for the same cards.
- `notes/probes-modes/Probe79.cs.txt`, probe B (a mode is the spell it would be alone), run again: nothing bad.
- Contract, checker and player folders in `dist/`; `docs/CODE_MAP.md` made again **after the last code change**.

## Hard limits
Checklist: `notes/engine-slice-checklist.md`. No per-card code. No supported card lost, games no slower.

## After this
Graveyard cards (70), each player (36), and colour in a cast trigger, mana, a counterspell in an ability (36): 142 cards; that ruling is written by this slice's reviewer. Then `notes/engine-ask-price-facts.md`, then group 4's rest (366).

## Readings for the user
None.

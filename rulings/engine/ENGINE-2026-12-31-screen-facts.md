# Engine ruling: screen facts (mana and board-wide effects)

Date: 2026-12-31 · **Built, reviewed and merged by Duet. Builder model: Sonnet. Reviewer model: Sonnet.** One build session and one review session. No walkthrough: additive facts only, no new decision type, no change to replacement, layers, copy, casting or pause/resume. If one turns out to be needed, stop and report; the slice then runs on Opus.
Advances: ROADMAP "New game screen", slice E (screen C waits for it).

**In plain terms:** the engine tells the screen who has how much mana and which spells would hit everything you have. Cost: one build and one review. What could go wrong: a count is off for an unusual land. Nothing is needed from you.

## Start when
Play screen A has merged (it has). Never beside another engine slice: after the identical-tokens slice unless that one is waiting.

## 1. What each permanent can make
For every permanent any player can see: the colours (and colourless) its mana abilities (CR 605.1a) could add, and whether an ability is usable now (untapped, not stopped by summoning sickness, its other costs payable). Lands, mana rocks and Treasures group by this on screen.

## 2. Floating mana
Every seat's mana pool by colour, with restricted or kept mana marked. Public (CR 106.4a, 106.4b).

## 3. Mana a player could still make
For every seat: how much more mana its usable mana abilities could make now, in total and by colour, with no action taken and nothing changed (I24). Public facts only: nothing from a hand or a library may change the number (P2). A source that makes one of several colours counts once in the total and once under each colour it offers. Where the amount can't be known without a choice or a random result, give the lowest and flag it as "at least".

## 4. Effects that hit everything
Each spell or ability on the stack says whether, as written, it would affect all creatures of a player, or all of their permanents (destroy all, exile all, damage to each creature, minus to all creatures, everyone sacrifices all), and whose. Read from the card's own effect data, never its name (I9). A narrower group ("all artifacts", "attacking creatures") is not "all". The page uses it to stop "Skip until my turn".

## Done when
- A test per item on real cards: a two-colour land, Command Tower, a Treasure, a mana creature with summoning sickness, floating mana after a partial payment, a board wipe and a one-sided one, and a single-target spell that is flagged by neither.
- A test that the facts for an opponent are the same whatever that opponent holds in hand.
- Additive `PlayerApi` change only; replay gives the same state; a random run of the four decks records the time cost of the new view (report if a view takes over 10% longer).
- A player folder in `relay/`.

## Hard limits
Checklist: `notes/engine-slice-checklist.md`. No new cards, no per-card code.

## Readings for the user
None.

## Added by Duet at the merge of 0.3.88 (before the builder started)
- **The slice before has merged**, so this can start. Read invariant I25 first: part 1 adds facts to each permanent's view, so they go through the token groups (`BattlefieldView`, one view per group) and part 3 walks groups, not permanents.
- **Speed:** with 3,000 Treasures (`token-bench treasure:3000`) no view over 0.5 s and a round of turns at most 6 s, as today; the report gives before and after.
- **First commit, two findings of the 0.3.88 review:** (1) `TestAnswersOf`, "may block": ask only about attackers someone else controls; today untapped attackers of one group raise a false alarm (`token-groups 303 304 tokens=60`). Then add the new facts to that list. (2) `TokenGroups.Key`: add the attacker's `WasBlocked`, as the walkthrough said; no answer of a group reads it today. The test that lists the state's members looks at numbers only; let it name the yes/no facts of `AttackerDecl` too.
- **Last commit:** `ENGINE-2026-12-31-instead-chains.md` (O-87), after the "same games" check. Cut first if room runs out.
- **Its reviewer writes the next ruling:** the engine half of "repeat a loop N times" (733.2, walkthrough), then group 3 of `notes/more-cards-ranking-2026-12-31.md`, unless the count of cards is behind by then; in that case group 3 first.

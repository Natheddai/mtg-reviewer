# Review: engine PR 64, ask the searcher when a search can find nothing (0.3.84)

**Verdict: approve.** Head `ecbfb12`, merged as `ad0faed`. No ruling: the user's small test slice (2026-12-27).

Checked
- Diff: only the condition for asking changed (`EngineSearch.StartSearch`, `EngineCastWays.NextLandSearch`); an empty answer is accepted.
- CR 701.23a/b: the player still looks at the cards and may find nothing. Asking is an interface choice the CR neither requires nor forbids.
- CI green on the head (10 check runs), no new warnings.
- Preview drops search triggers, so hidden libraries raise no extra request.
- Play `c27e431` with the 0.3.84 dll in a scratch copy: random-2 100 games and bot-v1 16 games ran clean but met no empty search. Scripted empty requests: both random bots, bot-v1 and the page's prompt code handle them.
- Dimmed spell (O-50): no card in the four pinned decks can trigger it. The only targeting discount there is Dwarven Mauler's, on equip abilities, which are priced per target. Play's known-fault line is wrong for these decks.
- Dragon mana: left alone as bigger than a small job; not re-checked.

Not blocking, for the Play re-pin
- The page does not say there is nothing to find, and needs a confirm for "Take none".
- Another seat's searches are still not logged, so O-21 stays open in part.
- The Known problems line stays until Play ships 0.3.84.
- `src/CHANGELOG.md` top entry repeats its version prefix.

Not checked: a live page game reaching a nothing-to-find search.

# Play ruling: the Hard bot

Date: 2027-01-01 · **Builder model: Sonnet. Reviewer model: Sonnet.** One build session, two at most, one review. No walkthrough.
Advances: ROADMAP "Hard bot and Deck Lab bot", step 2. The goals and limits there apply.

**In plain terms:** the start screen offers Normal or Hard. Hard tries moves on an imagined copy of the game before it
picks one. Cost: one or two build sessions, one review, and one long test run. What could go wrong: it does not reach 50%
against three Normal bots; then you get the numbers and decide. It will not see combat tricks or removal coming, because
it may not guess your deck. Nothing is needed from you until the link arrives.

## Start when
PR 41 is merged (engine 0.3.95 with `PlayerSeat.Imagine`, PLAYER_API.md 4zi). Ask the coordinator for newer bug reports first.

## Build
1. A new agent `bot-hard` 1.0.0. `bot-v1` is Normal and frozen: golden records pin its choices. (Its version after PR 41
   is the frozen one; the loop answer there is the allowed change.)
2. Start screen: Normal or Hard for the bot seats, Normal preselected. Records carry the agent and its version.
3. **Guesses** come only from what Hard may know. It is given its own deck list (allowed under P2) and a card database of
   its own cards and the five basic lands. Its library is that list minus the cards it has seen. An opponent's unseen
   cards are basic lands of their commander's colours at a usual land share; the rest stay blank. No other deck file.
4. **Search** for priority actions, all attackers together, and blocks. It looks at opponents' next turn, and does not
   attack when the attack gains nothing. Other questions are answered as `bot-v1` does.
5. A fixed number of tries per decision, never a clock, written into the record. Whole-number scoring; ties broken by
   the seeded random. Core count or operating system never changes a move.
6. Nothing per card or per deck.
7. First, fix a race in `tools/verify` (`…-01684f2-review.md`): an overlay that arrives after `play.mjs` looks (the
   150 ms auto-pass outlasts the 40 ms settle) is reported as "cannot be clicked". Keep that fault for real covers.

## Done when
- One Hard against three `bot-v1`: **at least 50% of 1,000 games**, seeds 100000-100999, `--rotate-agents`, four decks.
  Those seeds are never run while building; practise on 2000-2999. Report the practice result first, then run the 1,000
  once, in parts, by a manual workflow. Below 50% after two sessions: report the numbers; Sir decides.
- A decision takes under 1 s typically and never more than 3 s; report the spread.
- Sir's case, built by hand as a position test (use Sir's bug report if one exists): the 2/2 stays home instead of
  attacking into an untapped 1/3 while an 8/7 and a 6/5 can hit back.
- A test that Hard's guesses do not change when the hidden cards change (I26 in the engine); same seed, same game on
  Windows and Linux; replay matches.
- `verify` on real Windows 0 faults; CI green; the final report gives the download link.

## Notes for the builder
`Imagine(Guess)` and `ImaginedGame.Copy()` are the tools; the engine gave about 1,800 to 2,000 tries a second on four
cores. `BotV1Core.Decide` takes a combat preview, which an imagined game does not offer. An engine gap goes in the report.

## Known limits
Hard guesses no opponent spells. The Deck Lab bot is the next step, with its own ruling.

## Readings for the user
None.

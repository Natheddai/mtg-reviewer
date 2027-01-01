# Play ruling: "do it again, N times"

Date: 2027-01-01 · **Builder model: Sonnet. Reviewer model: Sonnet.** One build session and one review session. No walkthrough.
Advances: ROADMAP "Huge numbers" 4, the Play half.

**In plain terms:** you do your combo once by hand, press Repeat, say how many times, and see what it gives. Each opponent
may stop it partway. Cost: one build and one review. What could go wrong: the button is offered late or explains badly
why a round can't be repeated. Nothing is needed from you until the link arrives.

## Start when
The Hard bot (mtg-play PR 42) is merged. Ask the coordinator for newer bug reports first. The engine half is in the
pinned engine (PLAYER_API.md 4zh, since 1.39.0): no re-pin is needed.

## Build
1. **Repeat** button when you have priority. It asks `PreviewLoop()` only when pressed, never at every redraw.
2. **The pop-up:** one entry per round the engine offers, shortest first: its steps as sentences and what one round
   changes for each player (life, cards, poison, mana, permanents). `Steady` false: say the amounts may not repeat.
   `WhyNot`, `MostWhy` and `WhyNone` are shown as given. A number box (1 to `Most`, else 10,000) and Repeat.
3. **Send** `ProposeLoop` with the round and number. Show that it is working while it runs (it can take minutes).
4. **After:** say how many rounds were done, and why it stopped if early (`LoopEndedEvent`); the log names the start and end.
5. **Answering** a bot or another player's loop exists already; add the per-player gains and losses (`PerRound`) to that
   question.
6. **You stopped it:** when `MustAct` is set, say in plain words that you must do something different before passing.
7. Carried from the "Resolve all" reviews: identical triggers share one order line even when their cause text differs,
   if the engine gives no other difference (else report why); unticking "Always resolve all" during a run redraws the
   run line at once.

Bots never propose a loop and keep their versions and choices.

## Done when
- A game test with a real repeatable round: preview, propose 50, and the board and log match; a proposal refused with
  the engine's words; a round that ends early says why; replay matches; hidden cards never shown (P2).
- The button is offered with nothing to repeat only as a plain "nothing can be repeated now" with the reason.
- Screen check passes at 1920x1080, normal and Large; `verify` on real Windows 0 faults; CI green; the report gives the
  download link.

## Known limits
Loops over several steps or turns, and loops shared by two players, are not in the engine.

## Cost
The merged row in `notes/slice-costs.md` carries dollars: the reviewer reads both sessions' totals before merging (milestone 4).

## Readings for the user
None.

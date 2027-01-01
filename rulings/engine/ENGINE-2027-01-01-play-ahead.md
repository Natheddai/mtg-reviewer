# Engine ruling: a bot can play ahead on a copy of the game

Date: 2027-01-01 · **Built, reviewed and merged by Duet, Opus** (pause/resume staging and hidden information; START §10.1). **Written walkthrough first** (§10.5): the methods, the field table, the leak test.
Advances: ROADMAP "Hard bot and Deck Lab bot", step 1 (user, 2027-01-01). Goes before further new mechanics.

**In plain terms:** today the engine can only tell a bot how one combat would go if nobody did anything else. After this a bot can take a copy of the game, fill the cards it can't see with guesses, and play on as it likes: cast, attack, let the opponents take their turns, and see where it ends up, many times a second. No player or bot gets to see anything new. What could go wrong: a copy that lets a real hidden card show through, and not being fast enough. Nothing is needed from you.

## What it does
On `PlayerSeat` (PlayerApi 1.40.0), names the builder's:
- **Imagine(guess)**: a game of its own, or a refusal (I15). The guess holds, per seat, card definitions for its hand, its library in order and any face-down exile; the definitions they are looked up in; and a random seed. Each list has one entry per card of its zone; an empty entry, or a seat left out, stays the blank placeholder, and an entry for a card the seat already sees changes nothing. A list of the wrong length is refused.
- The imagined game: the pending request, submit, the view of any seat, card facts, game over and winner, and **copy**. No log and no `GameEngine` comes out of it.
- **Full rules**, unlike a preview: offers are built, spells and abilities can be used, triggers that draw, search or roll happen. Every request kind that can arise can be answered.
- Imagine is allowed only when the pending request is **the asking seat's own** priority, declare attackers or declare blockers request, with no staging open. Choices inside a cast or a resolution are tried by playing into them on a copy.

## Nothing hidden leaks
- Replaced, as `Redact` does now: every library (401.2) but a top card the seat may see, other hands (402.3), face-down exile it may not look at (406.3). A commander keeps its identity (903.3). The random state comes from the guess's seed.
- The seat's own library is guessed too: it knows which cards are left, not their order. Knowing a top or bottom card (scry) is the caller's to put in the guess.
- A definition is looked up only in what the caller hands over and the cards the seat can already see, never in the game's own database: whether an unseen name exists there would tell an opponent's deck list.
- Engine memory and the copied log: every field is named in a table, as `SandboxFieldTable` does, and what the imagined game reads of the real log's hidden part answers nothing.
- **The test that decides:** two real games alike in all that seat S may see, with hidden cards and the random state permuted, given the same guess and the same answers, give the same requests and views, on random games at many points. It has an ablation that fails by name.

## Determinism and speed
- Same position, guess and answers: same result, on Windows and Linux. No clock (I1).
- Copies can be played **on several threads at once**, with the same results as on one. Name every static cache.
- **Target, 4 cores:** 1,000 tries in 1 second, each a copy of a mid-game four-player position played 50 answers on. That is about 80 µs an answer; today an answer costs about 500 µs in random games, so offers and payment plans will need to be cheaper (built only when read, or kept).
- The first commit adds a command that measures this on fixed seeded positions, with memory used. Report the number reached. If the target is missed, say where the time goes; the review rules a speed slice before Play builds Hard. Never trade a rule for speed. If it still misses after that slice, the user is asked before Hard's goal or waiting time changes; neither is lowered quietly.

## Done when
- A test plays imagined games to the end from seeded positions: casts, abilities, combat, a search, a random result, a player leaving; no request is unanswerable and nothing throws.
- I24 extended: the real game (state, log, pending request, random stream) is unchanged after any imagined play.
- The leak test, the thread test and the measurement above pass or are reported.
- Previews, and random games on seeds 0 to 999, give the same logs as before; their speed is no worse.
- Contract, checker and player folders in `relay/`.

## Hard limits
Checklist: `notes/engine-slice-checklist.md`. No bot, no scoring and no guessing strategy in the engine: it plays what it is told. No DSL change. Too big for one session: ship the imagined game with the leak test first, then speed.

## Readings for the user
None.

# Walkthrough: a bot plays ahead on a copy of the game

For `ENGINE-2027-01-01-play-ahead.md`. Written against engine 0.3.91 (`9298202`) by the reviewer of that version. Nothing here was built, but for the times in §7. Names are proposals. **Go-ahead: given**, for this design; stop and ask if the code makes you leave it.

## 1. Two kinds of copy
Today's preview is a *sandbox* (`_preview != null`, `IsSandbox`): nobody acts, hidden triggers are left out. The imagined game is the opposite: full rules, on guessed cards. So it is **not** a sandbox: `_preview` stays null, and a new field `_imagined` (who asked; the commanders' names, §3) says what it is. Each `IsSandbox` site then does the ordinary thing. `ProposeLoop` is refused there ("a copy can simply play on"), and no marks are kept.

## 2. The methods
```
PlayerSeat.Imagine(Guess guess) -> ImagineResult(ImaginedGame? Game, string? Refused)
Guess(CardDatabase Definitions, ulong Seed, ImmutableArray<SeatGuess> Seats)
SeatGuess(int Seat, ImmutableArray<string?> Hand, ImmutableArray<string?> Library, ImmutableArray<string?> FaceDownExile)   // library: top first
ImaginedGame: DecisionRequest? Pending; SubmitResult Submit(DecisionResponse); PlayerView View(int seat); CardFactsView? CardFacts(string id); bool IsOver; int? Winner; ImaginedGame Copy()
```
`ImaginedGame` holds a private `GameEngine` and has no way to it or to a log. Refused with a reason (I15): not this seat's own priority, attackers or blockers request; `OpenStaging()`; a list of the wrong length; a seat named twice; a definition that isn't in `Definitions` or among what the seat can see. That last reason reads the same whether or not the real game knows the card.

## 3. Building it
One constructor, from the real engine, the seat and the guess. Everything is made from the **redacted** state, never from the real one with parts taken out later.

1. **Hidden cards are new objects.** Every card in a library, another seat's hand or a face-down exile the seat may not look at is dropped and made again from the guess, field by field: id, definition, owner, zone.
2. **Their ids are new too.** Today an id in a library is the card's place in the deck list (`GameCreatedEvent` numbers the lists in order, a shuffle only reorders the ids). In a search or a scry the imagined game shows ids, and a seat that knows its own list could read its real library order from them. So the new ids count up by seat, zone and position, from 1,000,000,000: `NextObjectId` stays as it is, and a card that comes into play gets the id the real game would give. The seat's own hand keeps its ids; a library top the seat sees gets a new id like the rest.
3. **A commander in a hidden zone is not marked.** `Redact` leaves a commander where it is, so its real place in a library, or whether it is in hand or library, would show. Here the key goes to the first card of that player's guess (hand, then library) with the commander's definition; if there is none, no card has it, and nothing is refused, because the refusal would tell. `CommanderDefId` finds the name through the objects: in an imagined game it reads the names kept in `_imagined` (who the commanders are is public, 903.3).
4. **Random state and seed** from the guess: `Rng` and `GameState.Seed`.
5. **Definitions:** collect every definition id in the redacted state (objects and every record: stack, delayed triggers, effects, copies, casts this turn) and the seat's own deck list; close over what those cards name (tokens, Adventure, prepare spell, other face); take these from the real database, and everything else from `Definitions`. On a clash the seat's own wins. Never ask the real database for an id of the guess. Work out the `Any...` switches of `CardDatabase` in its constructor here: they are filled lazily today, and two threads would write them.
6. **The question:** a priority request is asked anew (`EmitPriorityRequest`, same request number), because its offers name hidden ids. Attackers and blockers requests name public things only and are kept.
7. **Other ids in the state:** go through the members that hold an object id (`TokenGroupTests` lists them) and say for each why it can't name a hidden card, or map it. `ExileLinks` is one to map.

## 4. The log
Copying the log and guarding each reader is how the preview does it; here there are about 25 readers and full play reaches them all. Instead the imagined game's log **begins as a public extract** of the real one, so no reader has to be trusted:
- A table by event type: keep, keep if public, drop. A test fails on a type it doesn't name.
- Drop: `GameCreatedEvent` (every deck list), every `DecisionLoggedEvent`, shuffles, scries, cards put on the bottom, reveals to one seat. Keep if public: a move or draw, when the card lands in a public zone; its old id goes if it came from a hidden one. Keep: tokens, damage, life, counters, triggers queued and placed, rolls, losses, copies, replacement and continuous effects.
- `EventAt` already finds an event whose place isn't its number. A sentence whose cause was dropped goes without it.
- `KnownDefinitions` reads the deck list from the log's first event: here `CardFacts` answers for any definition of the imagined database, which holds nothing else.

## 5. The field table
`ImaginedFieldTable`, beside `SandboxFieldTable`, by reflection; two columns, *Imagine* and *Copy*.

| fields | Imagine | Copy |
|---|---|---|
| `State`, `Cards`, `_log`, `Pending` | §3, §4 | the same reference; `_log` a new list |
| `_seq`, `_nextRequestId`, `_damageDealtFor` | copied | copied |
| staging held in records (`_cast`, `_activation`, `_search`, `_optional`, `_effectChoice`, `_triggerTargets`, ...) | null (`OpenStaging`) | the same reference |
| staging that changes in place: `_pendingReplacement` (`SetRemainder`), `_sbaBatch.Departed`, the lists of `_group`, `_carriedDamage`, `_loop` | null | cloned, lists too |
| `_mustAct` | (player, the log's length) if the question says `MustAct`, else null | copied |
| `_marks`, `_noTargets`, `_boardMana`, `_known`, `_preMove` | fresh | fresh; `_preMove` copied |
| `_preview` | null | null |
| test seams | default | copied |

`Copy` works at **any** question, in the middle of a cast too; that is how choices inside a cast are tried. Look through the tails (`ReplacementTail` and its kin) for a list that is changed in place.

## 6. The tests that decide
1. **The leak test.** Two real games the seat can't tell apart; same guess, same answers; the requests and the views of all seats must be equal, over random games at many points. The second game differs in **all** of: definitions in hidden zones, some replaced by cards the first game never had; the order of ids in each library; a commander's place in a library, and hand against library; face-down exile; random state and seed; the same changes in the log's events; a database with cards taken out. `PreviewTests.Permuted` turns definitions round and leaves ids and commanders alone, so it would miss §3.2 and §3.3.
   Ablations, each failing by name: real ids kept; commander left in place; whole log copied; the real database asked; random state kept.
2. **The truth test.** Guess the real hidden cards and pass the real random state as the seed: the imagined game must then go exactly as a fork of the real one, answer for answer, hidden ids aside. This shows the rules are full.
3. **Copy:** at every kind of question met, copy, play both on with the same answers: equal; play only one on: the other hasn't moved.
4. **Threads:** the same plays on one thread and on four, digests equal. Shared between copies: the tables kept per state (`LayerMemos`, `ReadMemos`, `TokenGroups`, `EffectFacts`, `CopiesById`) and the parse caches. Name each static in a table, with why it is safe.
5. **To the end**, and **the real game unchanged** (I24), as the ruling has them.

## 7. Speed, measured
Release build, four decks at turn 24, about 20 permanents, 50 random answers from there, mostly passes:

| | now | with `notes/sba-kept-trial.diff.txt` |
|---|---|---|
| an answer, one core | 222 to 365 µs | 86 to 110 µs |
| of it offers | 10 to 70 µs | 10 to 24 µs |
| four threads together | 58 to 101 µs | 22 to 34 µs |
| a copy (log of 2,700 events) | 3 to 13 µs | the same |

The goal, 1,000 tries of 50 answers in a second, is 20 µs with four threads together. So the trial alone comes close, on these positions. On four threads the results were the same as on one in all 560 tries.
- Put the trial in the **first commit**, with its field in both tables and an ablation; run the 1,000 games against the last version: same logs.
- After that, half of what is left is still that check, when something did happen. Each event makes a new state and every creature is worked out again. If the goal is missed, look there first, then at offers built only when read. About 20 KB are allocated an answer; say what share is collecting garbage.
- A bot that really casts costs more than these passes. Measure both: random answers, and answers that always act when they can.

## 8. Order, and where to split
1. First commit, ships alone: the trial, and the small repairs the ruling lists.
2. Imagine, with the leak and truth tests. 3. Copy, threads, the measuring command.

Stop after 2 if the session passes 150,000 tokens: what is there can be merged, and 3 is a slice of its own. Speed beyond the trial is never in this slice.

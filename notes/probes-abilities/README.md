# Probes: does the game offer every new activated ability, does every new trigger go off? (compiler PR 42)

Scratch scripts, kept for the next card slice's reviewer. Paths are `/tmp/...`; run in this order.

1. `/tmp/new.txt`: the new cards' names, one a line (`card-status.tsv` of the head minus the one of `main`).
2. `dump.py <compiler checkout>`: compiles them into `/tmp/new.json` with their printed text.
3. `read.py`: reads costs, trigger phrases and protection from the printed text by itself and compares; then prints each different effect text beside its data, to read by eye.
4. `games.py`: a copy of `tools/card-play` with `Player.diff` applied and `tools/engine-checkcard` beside it. One game per ability: pay its cost, aim it, resolve it; once without the thing to sacrifice, where it must not be offered; each trigger counted at the right and at the wrong moment. A land for mana may have two effects at most. 283 games took 15 s.
5. `raw_checker.py`: on a scratch copy pinned to a newer engine, the cards our own oracle refuses and the engine's checker takes.
6. `triggers.py` (PR 43): one game per card with its real trigger, at the right and at the wrong moment, and each ability the random boards miss. Needs the same copy of `card-play` with `Player.diff`, and `/tmp/todo.json` (names). The random boards: `notes/probes-described-targets/`, in a scratch copy of the engine at the pinned merge; `judge.py` needs a line for "nonblack" (`q['col']`).
7. `returns.py` (PR 44): one game per new card with its real cost, trigger and effect: returns, exile (and until the source leaves), Clue and Food (the token is used), mana, the host's bonus. It adds its own steps (`tokens`, `useToken`, `handIs`, `drew`, `manaMade`) to the copy of `Player.cs`; needs a fresh copy with `Player.diff` applied. 255 games take 10 s; names on the command line play only those cards.
8. PR 45, reading without long printouts: `show.py` prints named cards as text beside short data (after `dump.py`; `/tmp/pick.json` holds the names), `compact.py` prints one card for each form of the rest (350 cards: about 190 forms, 53 KB). `other.py`: every supported or waiting card whose "other" sits in a spell or in a later effect. `look.py` (needs `two.py`): which cards pass once one printed description is swapped for a known one.

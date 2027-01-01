# Probes: does the game offer every new activated ability, does every new trigger go off? (compiler PR 42)

Scratch scripts, kept for the next card slice's reviewer. Paths are `/tmp/...`; run in this order.

1. `/tmp/new.txt`: the new cards' names, one a line (`card-status.tsv` of the head minus the one of `main`).
2. `dump.py <compiler checkout>`: compiles them into `/tmp/new.json` with their printed text.
3. `read.py`: reads costs, trigger phrases and protection from the printed text by itself and compares; then prints each different effect text beside its data, to read by eye.
4. `games.py`: a copy of `tools/card-play` with `Player.diff` applied and `tools/engine-checkcard` beside it. One game per ability: pay its cost, aim it, resolve it; once without the thing to sacrifice, where it must not be offered; each trigger counted at the right and at the wrong moment. A land for mana may have two effects at most. 283 games took 15 s.
5. `raw_checker.py`: on a scratch copy pinned to a newer engine, the cards our own oracle refuses and the engine's checker takes.

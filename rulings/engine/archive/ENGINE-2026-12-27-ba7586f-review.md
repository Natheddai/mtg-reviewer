# Review: housework slice 1, documents (reviewer 180, engine 62, compiler 36, play 28)

**Verdict: approve.** Heads: reviewer `8d63af5`, engine `ba7586f`, compiler `8c376d3`, play `24fcd38`. Depth T0 plus the docs-restructure check.

**Checked**
- Diffs of every Start, State, way-of-working and checklist document, old against new.
- `tools/removed_lines.py`: finished on engine, compiler and play; on reviewer it ran out of time partway (START hits read, the other documents by diff only).
- No schema, contract or code change, so the shared format is as before. The one tool line adds `notes/archive/` to history.
- The CI-warnings step is still in START §1. No live document points at the retired `docs/WORKING.md` or `docs/WORKFLOW.md`.
- Reading sizes recounted from the files: they match the table in `notes/slice-costs.md`.

**Small losses, restored in this record**
- "No supported card lost, no slowdown" (user) and "start no card a limit would cut off": engine checklist.
- Card play scripts never compared with what the engine did; report a disagreement: compiler checklist.
- Relaying decks and card status after a compiler merge; a red run on `main` is fixed first: START.
- The two engine follow-ups held for after milestone 3: ROADMAP "Later".

**Dropped on purpose, accepted:** the weekly usage target and proportion check; "read all of INVARIANTS for commit-path slices" (now the entries touched).

**For slice 2:** `rulings/engine/ENGINE-2026-12-27-housework-tests.md`.

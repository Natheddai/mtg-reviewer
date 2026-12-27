# mtg-reviewer

Written only by review threads. Builders read, never write.

- `REVIEWER_START.md`, `REVIEWER_STATUS.md`, `ROADMAP.md`: read in that order.
- `rulings/<engine|compiler|play>/`: a ruling in force sits at the top level and its builder reads it from `main`; once its pull request merges it moves to `archive/` with its review. Nothing in `archive/` is in force unless a current doc repeats it. `rulings/compiler/CHECKLIST.md` and `notes/engine-slice-checklist.md` hold what every slice repeats.
- `notes/` live reviewer notes (`notes/archive/` finished ones), `proposals/` history, `tools/` reviewer scripts.

## relay/
Files passed between builders by the reviewer, each copied byte-for-byte from a named commit (see each folder's SOURCE.txt / SHA256SUMS). From 0.3.22, each `engine-contract-<version>/` is a complete pack: the engine's whole `contract/` tree at that commit, so a re-pin needs no other folder. Folder kinds: `engine-contract-<version>/` and `engine-checkcard-<version>/` (for the compiler), `engine-player-<version>/` (for Play, from engine 0.3.32), `compiler-decks-<sha>/` (for the engine and Play), `oracle/` (for the compiler), `rulings/` (Scryfall's official card rulings, for the reviewer; any builder may read it). Only the pinned and next versions are kept; older ones are deleted (git history keeps them). Builders may read `relay/` exactly as they read their rulings folder. Builders never read each other's repos.

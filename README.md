# mtg-reviewer

Written only by review threads. Builders read, never write.

- `rulings/engine/ENGINE-<date>-<sha>.md`: rulings for the Engine builder (`Natheddai/mtg-engine`).
- `rulings/compiler/COMPILER-<date>-<sha>.md`: rulings for the Compiler builder (`Natheddai/mtg-compiler`).
- `rulings/play/PLAY-<date>-<slug>.md`: rulings for the Play builder (`Natheddai/mtg-play`); `rulings/play/CLAUDE.start.md` is Play's Start doc, which Play commits verbatim as its `CLAUDE.md`.
- `proposals/`: process proposals (history once ruled), `notes/`: reviewer notes, `tools/`: reviewer scripts (e.g. `removed_lines.py`).

Builders: fetch the named file from `main` (`gh api repos/Natheddai/mtg-reviewer/contents/<path> --jq .content | base64 -d`, or a shallow clone) and commit it verbatim to your own `rulings/`. The coordinator's message that starts your thread names the file.

## relay/
Files passed between builders by the reviewer, each copied byte-for-byte from a named commit (see each folder's SOURCE.txt / SHA256SUMS). From 0.3.22, each `engine-contract-<version>/` is a complete pack: the engine's whole `contract/` tree at that commit, so a re-pin needs no other folder. Folder kinds: `engine-contract-<version>/` and `engine-checkcard-<version>/` (for the compiler), `engine-player-<version>/` (for Play, from engine 0.3.32), `compiler-decks-<sha>/` (for the engine and Play), `oracle/` (for the compiler), `rulings/` (Scryfall's official card rulings, for the reviewer; any builder may read it). Only the pinned and next versions are kept; older ones are deleted (git history keeps them). Builders may read `relay/` exactly as they read their rulings folder. Builders never read each other's repos.

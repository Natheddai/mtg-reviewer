# mtg-reviewer

Written only by the reviewer chat. Builders read, never write.

- `rulings/engine/ENGINE-<date>-<sha>.md`: rulings for the Engine builder (`Natheddai/mtg-engine`).
- `rulings/compiler/COMPILER-<date>-<sha>.md`: rulings for the Compiler builder (`Natheddai/mtg-compiler`).
- `proposals/`: process proposals (history once ruled), `notes/`: reviewer notes, `tools/`: reviewer scripts (e.g. `removed_lines.py`).

Builders: fetch the named file from `main` (`gh api repos/Natheddai/mtg-reviewer/contents/<path> --jq .content | base64 -d`, or a shallow clone) and commit it verbatim to your own `rulings/`, as before. The user's message names the file; the newest file in your folder is the current ruling.

## relay/
Files passed between builders by the reviewer, each copied byte-for-byte from a named commit (see each folder's SOURCE.txt / SHA256SUMS). Builders may read `relay/` exactly as they read their rulings folder. Builders never read each other's repos.

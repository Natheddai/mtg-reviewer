# Review: compiler PR 16, C6 card-status list (head `725ad3a`, merged `32e978b`)
Reviewer: Sonnet. Verdict: **approved**. CI on the head: test 3.10/3.13, corpus-line, lint all success (both push and pull_request runs).
- Ruling pass bar met: 32502 rows + header; status counts equal the corpus line (2998/29445/58/1/0); header file 19 lines; byte-stable (CI corpus-line diffs both files); tests cover row count, pass flag, sorting, deck column, deck-report agreement (no card disagrees); no verdict bugs reported, corpus line unchanged.
- File size 4,569,248 bytes (4.4 MiB), over the 4 MB line: **accepted, no compression** (plain text, ~0.99 MB gzipped, read directly by the ranking; Git compresses it).
- Triage wording applied to all cards: **accepted**; the ruling asked for the triage's own wording and the function is the same one. Deck cards match the triage groups exactly (tested).
- Noted, not required: `;` inside a phrase becomes `,`; `decks` includes basics. Layout-only failures (split, modal_dfc, prepare) are not phrases: the ranking drops them.
- Published: `relay/compiler-card-status-725ad3a/`.

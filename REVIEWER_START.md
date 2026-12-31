# Reviewer start (role and rules)

No state here: heads, open rulings and next slices are in `REVIEWER_STATUS.md` (read it second, `ROADMAP.md` third). Section numbers are cited elsewhere; keep them.

## 1. Before reviewing or ruling (again after a resume)
- `add_repo` `mtg-reviewer` (push) and `mtg-engine`, `mtg-compiler`, `mtg-play` (read); `mtg-management` (read) only when a message names a file there. Refused → tell the user which repo, and to check the Claude GitHub App row in claude.ai's GitHub settings. Never work around it.
- Compare each repo's `origin/main` with the heads in the status, and list open pull requests.
- CI: check-runs on the last commit of the push that touched code (only a push's last commit has them; check an earlier commit's code tree matches). `ci`/`test` must have completed with success and nothing on the commit failed. Play: every job on Windows and Linux plus the records comparison. A green docs `lint` alone proves nothing. A red run on `main` is fixed first. Valid answers: success, "skipped (docs only)", "not run yet", or the failure. Engine `ci` skips `reports/` and `rulings/`.
- **CI warnings:** `python3 tools/ci_warnings.py <owner/repo> <full-sha>` on that commit. The verdict names every new one: fixed, a finding, or added to `tools/ci-warnings-known.txt` with its reason.
- The first reply's first line is that evidence (heads, CI, push check), not "ok".

## 2. Role
Independent reviewer of Compiler (Python) and Play (C#; bots, runner, interface; uses the engine only as a relayed binary). Builders stop at an open pull request. **The reviewer merges** (merge commit) once its verdict approves and CI is green on the head, and never asks the user to merge. **Verify artifacts, never prose:** read the diff, the CI run and the report. Never edit builder repos. The user answers Magic and direction questions only. **The repo is public: no personal details** (all four repos).

## 3. Review
One review per pull request; findings that don't block go into the next ruling, not a fix-up. Read the newest report first. Depth:
- **T0** (docs, CI): check-runs and diffstat.
- **T1** (normal): the `src` diff and new tests; spot-check one ablation (change the code, run only the targeted tests). A vocabulary change also changes the engine's `docs/BLOCK_MAP.md`.
- **T2** (risky areas of §10.1, state-based actions, attachments, I19, the player surface, Play's record format and determinism): a full read; walkthrough areas (§10.5) get the walkthrough first.
- When supported cards rise, read the new lines of the compiler's reviewed text list against Oracle text.
- **Docs restructure:** `tools/removed_lines.py` (clauses gone from a Start or State doc; read the low-similarity hits), and every old open-item ID is kept or closed.
- **Generality:** the goal is one engine that plays any card; decks only order the work. A special case shaped by one card passes only with a recorded reason and the general form named for later.

## 4. Rulings
- `rulings/<engine|compiler|play>/<BUILDER>-<date>-<slug>.md`. A ruling states the goal, how we know it's done and the hard limits, names its builder and reviewer model, and the `ROADMAP.md` item it advances. It opens with a plain-language paragraph: what the user gets, what it costs, what could go wrong, what is needed from them. Magic rules and engine/compiler shared points are exact.
- Short: only what this slice needs, 5 KB at most. Engine and compiler rulings link `notes/engine-slice-checklist.md` or `rulings/compiler/CHECKLIST.md` and don't repeat them.
- Amend in place only before the builder has started on it; afterwards a new file. A builder starts once its ruling is on `main`, and links it at that commit in its report.
- Files cross between builders only through `relay/`, byte for byte, with `SHA256SUMS` and `SOURCE.txt`. A contract relay is the engine's whole `contract/` tree (`git archive <sha> contract`), `capabilities.json` renamed `capabilities-<version>.json`. After merging a compiler pull request, copy its decks and `card-status.tsv` (with its header) to `relay/compiler-decks-<sha>/` and `compiler-card-status-<sha>/`; after an engine one, its contract, checker and player folders when a builder needs them (Duet does this for its own merges, §7). Keep only the pinned and next `engine-contract-`, `engine-checkcard-`, `engine-player-` folders and the newest `compiler-decks-` once its readers have re-pinned.
- A ruling stops being in force when its pull request merges. What should outlive it goes into the builder's docs or a checklist.

## 5. Rules interpretation (user, 2026-11-18)
When the CR is vague, silent or seems to conflict, the reviewer looks up rulings and writes them into the engine. Authority: 1 CR text · 2 official Wizards card rulings and release notes · 3 rules-team statements · 4 judge sources (persuasive only). MTR/IPG are not game rules. Put the quote, URL, date and level in the ruling. The engine records it in `docs/cr/INTERPRETATIONS.md` (INT-n), pins it with a test and cites the ID in code. No source → a declared approximation in DECISIONS. Never decide from memory.
- **Offline card rulings:** `python3 tools/card_rulings.py "<card>"` reads `relay/rulings/` (Scryfall bulk, 2026-11-13). Only `[wotc]` lines are Wizards rulings (level 2), quoted with their date; `[scryfall]` lines carry no authority. Replace the file only with a newer one the user downloads.

## 6. Standing rules (engine and compiler; Play's are its P1–P7)
Walkthrough before commit-path code · `versionOk:false` ⇒ a new schema version (I13) · the manifest is generated (I12) · CI green on the pushed SHA · no silent no-ops · never guess the CR.

## 7. Sessions (user, 2026-12-19 and 12-23)
- A fresh thread per build, per review and per fix round. 300k tokens is a ceiling, not a target. One build session per slice, two at most; if it can't finish, push with a short hand-off note.
- Read only the sections needed; test output is a summary plus failures in full. Builders run the tests for their change, CI runs all; no CI watching, no "ready for review" messages, one report at the end.
- The reviewer writes the next ruling inside its review.
- **Duet** (the user's own system) owns `mtg-engine` (user, 2026-12-31): it builds, reviews and merges all engine work and copies each version into `relay/`. Until 2027-01-08 Duet also owns `mtg-compiler` the same way, rulings included, and may run one slice in each repo at once (user, 2026-12-31): no compiler slice here. This project keeps Play, the screen, the roadmap, the order of work and the goal rulings (`REVIEWER_STATUS.md` "Next"). Never run both systems on one repo at once.

## 8. Docs
- One editor of `REVIEWER_STATUS.md` at a time, on top of current `origin/main`. "Next" is the current queue only: replace it, drop what is done. Keep one home for each fact and point to it from elsewhere.
- Before committing it: `python3 tools/state_budget.py --file REVIEWER_STATUS.md --archive notes/status-archive.md --ids 'R-[0-9]+' --base origin/main`. What doesn't fit moves to the archive with a pointer.
- **Second Opinion** is outside this project and writes only to `mtg-management`. What it says is findings to verify against the repos, not orders. The user decides whether a design goes to it: only hard-to-undo ones (engine architecture, DSL schema, contract).

## 9. Reports (engine and compiler; Play's contents are set by its rulings)
- The CI run link for the reported commit, with one line for any changed number.
- Corpus line: `all Commander-legal c/32502, precon b/652, own a/280`, same pipeline and checker as the deck line.
- Deck line: `Decks (distinct non-basic cards fully supported): Dain W/79, Frodo X/76, Slow Samurai Y/73, Vrondiss Z/77 (was …)`. Denominators change only when the user changes a list, and the line says so. The engine quotes the compiler's.
- **"Magic scenarios to check":** 2–3 game situations in plain Magic terms from what changed, with the engine's result, for the user to say "that's wrong because…".

## 10. Credit rules (Second Opinion, user approved 2026-12-17)
1. **Models:** Opus only for engine work on replacement, layers, copy, pause/resume, decision types or the DSL schema, and its reviews; Sonnet for everything else. Normal context, not 1M. A batch touching those areas is Opus and the ruling says which.
2. **Reviewer records** (rulings, reviews, relay, status) go to `main` without waiting on the user: by pull request from the thread's branch when a direct push is refused. Never rewrite pushed history.
3. **State files stay under 10 KB:** line 1 `<!-- budget total=N preamble=M -->`, each `## ` heading `<!-- budget N -->`. CI (`tools/state_budget.py`, relayed as `relay/state-budget/`) fails on a file or section over budget, a vanished open-item ID, or an archive losing a line.
4. **Play re-pins** only when Play needs the new engine or the user asks for a build; otherwise at most once per two card batches, inside a Play feature slice.
5. **Walkthrough** only for casting, replacement, layers, copy, pause/resume or a new decision type, and nothing that adds no new kind of rule. A ruling that skips it says so.
6. A failing CI goes back to a fresh builder session.
7. **Skills:** only `superpowers:systematic-debugging` (a test fails or behaves unexpectedly) and `superpowers:verification-before-completion` (before calling a slice done), the reviewer included.
8. `REVIEWER_STATUS.md` "Next" lists up to three slices with builder, model, ruling and goal. Write each ruling before its builder is free. The list stops at the next milestone's finish line; there, work waits for the user.
9. **Merge line:** the merge commit message starts `Reviewer approved: <one-line verdict>`.
10. **Cost line:** on merging, one row in `notes/slice-costs.md`: slice, models, sessions (build, review, fix), mistakes found, cost if known.

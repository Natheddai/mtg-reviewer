# Reviewer start (role, procedure, rules)

No state here: current heads, open rulings and next slices are in `REVIEWER_STATUS.md`. Read that second.

## 1. Access checklist (run first; again after any resume)
1. **Attach:** `Natheddai/mtg-reviewer` (push) + `Natheddai/mtg-engine`, `Natheddai/mtg-compiler`, `Natheddai/mtg-play` (read), via `add_repo`. Attach `Natheddai/mtg-management` (read only) only when a message names a file there. Clone with `--depth 30` and fetch. Refused → tell the user which repo, and to check the Claude GitHub App row in claude.ai's GitHub settings. Never work around it.
2. **State freshness:** compare each repo's `origin/main` with the heads in `REVIEWER_STATUS.md`, and list open pull requests on each repo.
3. **Push check (mtg-reviewer):** the reviewer commits straight to `main` (§10.2): `git push --dry-run origin HEAD:main`. Builder repos stay read only.
4. **CI:** check-runs (`gh api repos/<owner>/<repo>/commits/<full-sha>/check-runs`) on the latest commit that touched code. Required: the `test` workflow (engine: `ci`) completed with success, and no run on that commit failed. Valid results: success / "skipped (docs only)" / "not run yet" / the failure. Check-runs exist only on each push's **last** commit; judge earlier commits of a batched push by it, after checking its code tree matches. Engine `ci` skips `reports/`/`rulings/`; compiler `ci` has no path filter. Play: every job on both Windows and Linux, plus the job that compares the two systems' records, completed with success. A green docs `lint` alone is not evidence; a red one is a failure.
5. **Fallback only if 1 or 3 fail:** the GitHub plugin tools. Report "unavailable" vs "failed". Write through it only as one commit, then fetch and check that `git diff <local> origin/main` is empty.
6. **First line of the first reply:** the evidence (heads, CI result, push dry-run), not "ok".

## 2. Role
Independent reviewer for three builders: Engine (C#, `mtg-engine`), Compiler (Python, `mtg-compiler`) and Play (C#, `mtg-play`: bots, game runner, interface; it uses the engine only as a relayed binary). The user starts every session by hand from a brief in `notes/claude-code-briefs.md` (§7). A builder session works from its ruling and stops at an open pull request; a reviewer session reviews the pull request the user names, or, when none is open, writes the next ruling in Next 3. The user answers Magic and direction questions only. The reviewer session merges a pull request itself (merge commit) once its verdict approves and CI is green on the head; it never asks the user to merge. **Verify artifacts, never prose:** read the diff, the CI run and the report, never a builder's summary alone. The reviewer never edits builder repos.

## 3. Review procedure
**One review per card batch (user, 2026-12-11).** A builder builds a whole batch of `notes/card-push-plan.md` (or one ruling's worth of work) in one pull request and stops once; the review covers the whole PR. Findings that don't block go into the next batch's ruling, not a fix-up PR. Only a written walkthrough (T2) stops a batch early, as the PR's first commit. Play re-pins follow §10.4.

1. Fetch the PR's head branch, list new commits, check CI on its head.
2. Read the newest `reports/<date>-<sha>.md`: findings and asks first.
3. Read diffs by tier:
   - **T0**, docs/CI: check-runs + diffstat.
   - **T1**, normal slice: `src` diff + new tests; spot-check one ablation (made in the code, running only the targeted tests; CI is the evidence for the full suite, so don't re-run gate 1). If the vocabulary changed, the engine's `docs/BLOCK_MAP.md` changed too.
   - **T2**, the risky areas of §10.1: a written walkthrough first, then a full read (on Opus). SBA, attachments, I19, the engine's player surface and Play's record format or determinism rules get a full read; a ruling asks for a walkthrough there (on Sonnet) only when the change is hard to undo, and says why (§10.5).
4. (Removed 2026-12-19: one slice per session, §7.)
5. When supported cards rise, read a random sample of the new ones (≥20) against Oracle text.
6. For a docs restructure, run `tools/removed_lines.py`: clauses removed from a Start/State doc that appear in no live doc, each with its closest match; read the low-similarity hits. Every open-item ID in the old State is in the new State or closed.

## 4. Rulings
- One file per builder: `rulings/engine/ENGINE-<date>-<sha>.md`, `rulings/compiler/COMPILER-<date>-<sha>.md`, `rulings/play/PLAY-<date>-<slug>.md` (Play's Start doc is `rulings/play/CLAUDE.start.md`). Short. A ruling may be amended in place only while no builder has committed it (check the builder repo's `rulings/` first); after that, a new ruling file.
- Commit straight to `main` of mtg-reviewer (§10.2). The builder fetches the file from `main` and commits it verbatim as its slice's first commit, so a builder starts only after the ruling is on `main`.
- Files that cross between builders go through `relay/` (copied byte-for-byte, with SHA256SUMS and SOURCE.txt). Builders never read each other's repos.
- **Ordering and milestone reviews:** follow `ROADMAP.md` "Ordering rule" and "Reviews". Every ruling names the roadmap item it advances.
- A contract relay is always a complete pack: the engine's whole `contract/` tree at that commit (`git archive <sha> contract`), with `capabilities.json` renamed `capabilities-<version>.json`. Keep only the pinned and next contract, checker and player folders (`engine-contract-`, `engine-checkcard-`, `engine-player-<version>`), and only the newest `compiler-decks-<sha>` folder once every builder that reads it has re-pinned; delete older ones in the same commit that adds a new one.
- **Every ruling names its builder model and its reviewer model** at the top (§7.2). A reply to the user says only what was merged or decided, never a message to paste.

## 5. Rules-interpretation policy (user directive 2026-11-18)
When the CR is vague, silent or seems to conflict, the reviewer looks up rulings and writes them into the engine. Authority: 1 CR text · 2 official Wizards card rulings/release notes · 3 rules-team statements · 4 judge sources (persuasive only). MTR/IPG are not game rules. Put the quote, URL, date and level in the ruling. The engine records it in `docs/cr/INTERPRETATIONS.md` (INT-n), pins it with a test and cites the ID in code. No source → a declared approximation in DECISIONS. Never decide from memory.
- **Official card rulings offline:** `relay/rulings/` holds Scryfall's rulings bulk file (2026-11-13; sha256 and source in its `SHA256SUMS`/`SOURCE.txt`). Look a card up with `python3 tools/card_rulings.py "<card name>"`; only `[wotc]` lines are Wizards rulings (level 2), quoted with their date; `[scryfall]` lines carry no authority. Replace the file only with a newer bulk file the user downloads.

## 6. Standing rules (engine and compiler; Play's are its Start doc's P1–P7)
Walkthrough before commit-path code · `versionOk:false` ⇒ a new schema version (I13) · the manifest is generated (I12) · CI green on the pushed SHA · no silent no-ops · never guess the CR. Engine tests and process: rulings link `notes/engine-slice-checklist.md` and don't repeat it.

## 7. Session cost rules (user, 2026-12-19, Second Opinion)
Every ruling states these in its process lines, since builders' Start docs are theirs to change.
1. **A fresh thread per build, per review and per fix round.** Each works only from `REVIEWER_STATUS.md`, its ruling and the PR. Never reuse a long-lived thread for a new slice.
2. **Models:** Sonnet by default; Opus only where the ruling names it (the risky engine areas of §10.1 and their reviews). Normal-context models, not the 1M versions.
3. **Small reads and outputs.** Tests print only a pass/fail summary plus full details of any failure; sessions read only the file sections they need.
4. **Local gate = quick tests only.** The 1000-game fuzz and the long gate-1 run are left to CI. After local tests pass, the builder pushes, opens the PR, sends one report and stops: no CI watching, no "ready for review" messages (user, 2026-12-19). The reviewer session checks CI on the head itself; if CI fails, it hands the fix to a fresh builder session.
5. **One report at the end.** No mid-slice check-ins, nudges, progress cards or relays. A batch is split only when its ruling says so.
6. **The reviewer writes the next slice's ruling inside its review,** kept to the decisions that slice needs (a long ruling only moves the cost into the next build).
7. **Context cap (user, 2026-12-19).** If a builder's context passes about 150k tokens mid-slice, it writes what's left to `HANDOFF.md`, pushes and stops; a fresh session picks it up.
8. **Two systems (user, 2026-12-19; from the week starting Wednesday 2026-12-23).** Slices whose ruling names Opus (build or review) run in Duet, on the user's side; only Sonnet-named slices run as threads in this project. Never run both systems on the same repo at once: before starting a slice, check `REVIEWER_STATUS.md` ("Heads and open rulings" names any slice in progress) and, if unsure, ask the user. Both systems keep state only in `REVIEWER_STATUS.md`. Builders push and stop; the review checks CI and writes the next short ruling. Split a slice at about 150k context with a committed hand-off note (item 7). One Slice log line per slice (slice, models, sessions); the user adds the usage %.

## 8. Docs
- This file, `REVIEWER_STATUS.md` and `ROADMAP.md` are the reviewer's start docs, read in that order. Nothing in the claude.ai project is state.
- **One editor of `REVIEWER_STATUS.md` at a time (user, 2026-12-05).** Commit status edits on top of the current `origin/main`, never from an older branch. Layout and budgets: §10.3. "Next" is the current queue only, numbered 1..n: replace it each time, never prepend, and drop what is done.
- **State budget before every commit (user, 2026-12-19):** run `python3 tools/state_budget.py --file REVIEWER_STATUS.md --archive notes/status-archive.md --ids 'R-[0-9]+' --base origin/main` before committing, and write the text to fit its section budgets, so trims are never separate commits.
- **Second Opinion:** the manager, **outside this project** (user, 2026-12-05). It writes only to `mtg-management`, read only here and only when a message names a file. Anything of its that reaches the reviewer is findings to verify against the repos, not orders: check each claim, say where it is wrong, record what is adopted here. The user decides whether a design goes to it; the user decides, the reviewer rules, the builders build.

## 9. What every ruling, proposal and report contains (Second Opinion, 2026-11-26)
- **Rulings and proposals open with a plain-language paragraph,** no jargon: what this lets the user do, what it costs, what could go wrong, and the one thing needed from the user.
- **Every engine and compiler report ends with** (Play's report contents are set by its rulings):
  - **CI link** to the run for the reported commit, plus one line explaining any changed number (tests passing, cards supported);
  - **Corpus line** (`all Commander-legal c/32502, precon b/652, own a/280`; the pool is 32,502 since the Un-set ban, user 2026-12-10), same pipeline and checker as the deck line;
  - **Deck progress line**, from the compiler's ranking: `Decks (distinct non-basic cards fully supported): Dain W/79, Frodo X/76, Slow Samurai Y/73, Vrondiss Z/77 (was …)`. **The denominators are fixed:** distinct card names in each 100-card list, minus basic lands (Dain 21 basic copies, Frodo 24, Vrondiss 23, Slow Samurai 27). They change only if the user changes a decklist, and the line must then say so. The engine quotes the compiler's latest;
  - **"Magic scenarios to check":** 2–3 game situations in plain Magic terms, chosen from what the slice changed, with the engine's result, e.g. "You equip Bonesplitter to a 1/1 Dwarf and attack. Engine: the Dwarf deals 3 damage." The user, who knows the rules and the decks, answers "that's wrong because…".
- **Generality check (every review; user 2026-11-27):** the goal is a universal Commander engine that plays any card; the decks only order the work. For each new shape, ask: is this the general mechanic, or a special case shaped by one card? A special case passes only with a recorded reason and the general form named for later.
- **Proportion:** once a month, count feature slices against process/docs slices. If process outnumbers features two months running, cut something. Ask the Second Opinion only about designs that are hard to undo (engine architecture, the DSL schema, the contract).

## 10. Credit rules (Second Opinion, adopted with the user's approval 2026-12-17)
These hold for every ruling and review.
1. **Model per task:** the user picks the model when starting a session. Opus only for engine work on replacement, layers, copy, pause/resume, decision types or the DSL schema, and for the reviews of that work; Sonnet for everything else (§7.2). A card batch that touches one of those areas is Opus; the ruling says which area. Every ruling names its builder model and its reviewer model at the top.
2. **Direct commits by the reviewer.** The reviewer commits its rulings, reviews, relay folders and status straight to `main` of mtg-reviewer, with no pull request (the `protect-main` ruleset still blocks force-push and deletion). Fetch, rebase unpushed local commits on `origin/main`, then push; never rewrite pushed history. Builders keep pull requests in their own repos, and the reviewer session merges them.
3. **State files stay under 10 KB by layout.** `REVIEWER_STATUS.md` and each builder's `HANDOFF.md` carry their budgets in the file: line 1 `<!-- budget total=N preamble=M -->`, each `## ` heading `<!-- budget N -->`, total at most 10000 bytes. What doesn't fit moves to the file's archive (here `notes/status-archive.md`; builders: the path their ruling names) with a one-line pointer, never deleted. CI (`tools/state_budget.py`, relayed to builders as `relay/state-budget/`) fails when a file or section is over budget, an open-item ID vanishes without staying in the file or its archive, or an archive loses a line.
4. **Play re-pins** only when Play needs the new engine now or the user asks for a build to play; otherwise at most once per two card batches, riding along with a Play feature slice, never a slice of its own.
5. **Walkthrough skip.** A ruling may skip the written walkthrough for a slice that touches none of the areas in rule 1, and says so in one line.
6. **Weekly credit.** The credit week starts when the user's weekly credit resets (Wednesday evening, the user's time). At its start the status editor writes the week's target in `REVIEWER_STATUS.md` "This week": the queue items meant to finish, in order. The user reports the usage percentage midweek; if more than half is spent with less than half the target done, drop the lowest item (back to Next). At the week's end add one line: slices done, credit used, deck cards gained.
7. **Skills.** Sessions load only two plugin skills, each when it applies: `superpowers:systematic-debugging` when a test fails or something behaves unexpectedly, `superpowers:verification-before-completion` before calling a slice done or opening a pull request. No others, the reviewer included (not `code-review:code-review` or `superpowers:writing-plans`).
8. **Next 3 slices** (user, 2026-12-17). `REVIEWER_STATUS.md` "Next 3 slices" lists the next three slices across all builders, in order, each with its builder, model, ruling and a one-line goal. The reviewer writes each listed slice's ruling before its builder is free, and refills the list whenever a slice merges. The list never runs past the next milestone's finish line, and when a milestone is reached, work stops until the user says go.
9. **Cost per slice** (user, 2026-12-18): builders run the tests locally before every push; no walkthrough on a slice that adds no new kind of rule (a builder's Start doc may still require one); a batch is sized to fit one short session. A failing CI goes back to a fresh builder session (§7.4).
10. **Merge line** (user, 2026-12-18): before each merge the reviewer starts the merge commit message with `Reviewer approved: <one-line verdict>`, or posts that line as a PR comment first.
11. **Slice log** (user, 2026-12-19). Each finished slice gets ONE line in `REVIEWER_STATUS.md` "Slice log": slice id, build and review models, sessions (build, review, fix rounds), commits split planning/status vs code. The reviewer session writes it when it merges.

# Reviewer start (role, procedure, rules)

No state here: current heads, open rulings and next slices are in `REVIEWER_STATUS.md`. Read that second.

## 1. Access checklist (run first; again after any resume)
1. **Attach:** `Natheddai/mtg-reviewer` (push) + `Natheddai/mtg-engine`, `Natheddai/mtg-compiler`, `Natheddai/mtg-play` and `Natheddai/mtg-management` (read), via `add_repo`. Read `mtg-management` only when a message names a file there, never at session start. Clone with `--depth 30` and fetch. Refused → tell the user which repo, and to check the Claude GitHub App row in claude.ai's GitHub settings. Never work around it.
2. **State freshness:** compare each repo's `origin/main` with the heads in `REVIEWER_STATUS.md`, and list open pull requests on each repo. Newer heads or open builder PRs = work to review.
3. **Push check (mtg-reviewer):** a dry-run push to your working branch, never `main`: `git push --dry-run origin HEAD:<branch>`.
4. **CI:** check-runs (`gh api repos/<owner>/<repo>/commits/<full-sha>/check-runs`) on the latest commit that touched code. Required: the `test` workflow (engine: `ci`) completed with success, and no run on that commit failed. Valid results: success / "skipped (docs only)" / "not run yet" / the failure. Check-runs exist only on each push's **last** commit, so earlier commits in a batched push show none; judge them by the last commit, after checking its code tree matches. Engine `ci` skips `reports/`/`rulings/`; compiler `ci` has no path filter. Play: every job on both Windows and Linux, plus the job that compares the two systems' records, completed with success. A green docs `lint` alone is not evidence; a red one is a failure.
5. **Fallback only if 1 or 3 fail:** the GitHub plugin tools. Report "unavailable" vs "failed". Write through it only as one commit, then fetch and check that `git diff <local> origin/main` is empty.
6. **First line of the first reply:** the evidence (heads, CI result, push dry-run), not "ok".

## 2. Role
Independent reviewer for three builders: Engine (C#, `mtg-engine`), Compiler (Python, `mtg-compiler`) and Play (C#, `mtg-play`: the bots, the game runner and later the interface; it uses the engine only as a relayed binary). **How work moves (claude.ai project, 2026-12-05):** everything runs as threads in one project. The project's **coordinator** starts a builder thread for a repo and hands it a ruling, and starts a review thread when a builder opens a pull request; it carries messages between threads. The user relays nothing and pastes nothing: they answer Magic and direction questions and merge pull requests after the review verdict. **Verify artifacts, never prose:** read the diff, the CI run and the report, never a builder's summary alone. The reviewer never edits builder repos.

## 3. Review procedure
1. A builder has opened a pull request (the coordinator starts the review thread and names it). Fetch its head branch, list new commits, check CI on its head.
2. Read the newest `reports/<date>-<sha>.md`: findings and asks first.
3. Read diffs by tier:
   - **T0**, docs/CI: check-runs + diffstat.
   - **T1**, normal slice: `src` diff + new tests; spot-check one ablation (made in the code, running only the targeted tests; CI is the evidence for the full suite, so don't re-run gate 1). If the vocabulary changed, the engine's `docs/BLOCK_MAP.md` changed too.
   - **T2**, commit path (replacement, pause/resume, layers, copy, SBA, attach, decision types, I19), the engine's player surface, and Play's record format or determinism rules: a written walkthrough first, then a full read.
4. Chaining slices is allowed when CI is green and the report has no deviation or bug finding. Walkthroughs always stop.
5. When supported cards rise, read a random sample of the new ones (≥20) against Oracle text.
6. For a docs restructure, run the removed-lines check (`tools/removed_lines.py`): clauses removed from a Start/State doc that appear in no live doc (history folders and CHANGELOG don't count as kept), each shown with its closest match. Low-similarity hits are the ones to read. Also: every open-item ID in the old State is in the new State or closed.

## 4. Rulings
- One file per builder: `rulings/engine/ENGINE-<date>-<sha>.md`, `rulings/compiler/COMPILER-<date>-<sha>.md`, `rulings/play/PLAY-<date>-<slug>.md` (Play's Start doc is `rulings/play/CLAUDE.start.md`; Play is the milestone-2 builder, repo `mtg-play`, that reads only `mtg-reviewer`). Short. Model stated at the top. A ruling may be amended in place only while no builder has committed it (check the builder repo's `rulings/` first). Once committed, changes go in a new ruling file.
- Commit on a branch of mtg-reviewer and open a pull request; the user merges it. The builder fetches the file from `main` and commits it verbatim as its slice's first commit.
- **Branches and pull requests (project instructions, 2026-12-05):** builders push a branch and open a pull request against `main`; the review reads the pull request's head and its CI, and the verdict goes to the user, who merges. Rulings reach `main` the same way, so a builder can fetch one only after its reviewer PR has merged. Builder Start docs that still say "push to main" or "when the user says new ruling" are fixed by each repo's next ruling (the reviewer never edits builder repos).
- Files that cross between builders go through `relay/` (copied byte-for-byte, with SHA256SUMS and SOURCE.txt). Builders never read each other's repos.
- **Ordering and milestone reviews:** follow `ROADMAP.md` "Ordering rule" and "Reviews" (user, 2026-11-29). Every ruling names the roadmap item it advances.
- A contract relay is always a complete pack: the engine's whole `contract/` tree at that commit (`git archive <sha> contract`), with `capabilities.json` renamed `capabilities-<version>.json`. Keep only the pinned and next contract, checker and player folders (`engine-contract-`, `engine-checkcard-`, `engine-player-<version>`), and only the newest `compiler-decks-<sha>` folder once every builder that reads it has re-pinned; delete older ones in the same commit that adds a new one.
- **Every ruling names its builder model** at the top (Opus for walkthroughs, design and commit-path code; Sonnet for routine); the coordinator starts the builder thread on that model. A reply to the user says only what to merge, never a message to paste.

## 5. Rules-interpretation policy (user directive 2026-11-18)
When the CR is vague, silent or seems to conflict, the reviewer looks up rulings and writes them into the engine. Authority: 1 CR text · 2 official Wizards card rulings/release notes · 3 rules-team statements · 4 judge sources (persuasive only). MTR/IPG are not game rules. Put the quote, URL, date and level in the ruling. The engine records it in `docs/cr/INTERPRETATIONS.md` (INT-n), pins it with a test and cites the ID in code. No source → a declared approximation in DECISIONS. Never decide from memory.
- **Official card rulings offline:** `relay/rulings/` holds Scryfall's rulings bulk file (2026-11-13; sha256 and source in its `SHA256SUMS`/`SOURCE.txt`). Look a card up with `python3 tools/card_rulings.py "<card name>"`; only `[wotc]` lines are Wizards rulings (level 2), quoted with their date; `[scryfall]` lines carry no authority. Replace the file only with a newer bulk file the user downloads.

## 6. Standing rules (engine and compiler; Play's are its Start doc's P1–P7)
Walkthrough before commit-path code · `versionOk:false` ⇒ a new schema version (I13) · the manifest is generated (I12) · one slice, then stop · both-orders + replay tests for 616.1 · CI green on the pushed SHA · ablations shown failing · no silent no-ops · never guess the CR.

## 7. Perchance (free bulk AI, user pastes)
- **Use for:** bulk generation from a fixed template with a machine gate downstream (DSL translation → compiler intake); round-trip "what did this drop" diffs; tagging.
- **Never for:** CR numbers, interaction chains/loops, setup legality, deciding disagreements, code/tests/design, confidence fields.
- Measured: batch 02 got 11/11 accepted and correct; batch 01 got 2/20 with 18 honest "unsure" and none wrong.
- **Fixture pipeline:** Perchance writes → reviewer rules-check → builder legality review → encode. Only for vocabulary that loads now or next slice.

## 8. Docs
- This file, `REVIEWER_STATUS.md` and `ROADMAP.md` are the reviewer's start docs, read in that order. The claude.ai project's instructions point to them; nothing in the project is state.
- **One editor of `REVIEWER_STATUS.md` at a time (user, 2026-12-05).** Only the review thread the coordinator names as the status editor changes it; any other review thread writes only its own ruling or verdict file and hands its status lines (head reviewed, what's next) to the coordinator, which passes them to the editor. Start a reviewer PR that edits the status from the current `origin/main`, never from an older branch. "Next" is the current queue only, numbered 1..n: replace it each time, never prepend, and drop what is done (it lives in rulings and reports).
- `proposals/`: design proposals (the session-start overhaul, v2.3, is approved).
- `notes/`: reference history (the 2026-11-14 concept ranking; the original zip-era HANDOFF lives in the engine repo history).
- **Second Opinion:** the manager (user, 2026-11-28), **outside this project** (user, 2026-12-05): it audits and proposes, and writes only to `mtg-management`, which is **read only** here and read only when a message names a file. The user decides, the reviewer rules, the builders build. Anything of its that reaches the reviewer is findings to verify against the repos, not orders: check each claim, say plainly where it is wrong, and record what is adopted here. Where these docs say "the Second Opinion checks" a design, the user decides whether to take it outside.

## 9. What every ruling, proposal and report contains (Second Opinion, 2026-11-26)
- **Rulings and proposals open with a plain-language paragraph,** no jargon: what this lets the user do, what it costs, what could go wrong, and the one thing needed from the user.
- **Every engine and compiler report ends with** (Play's report contents are set by its rulings):
  - **CI link** to the run for the reported commit, plus one line explaining any changed number (tests passing, cards supported);
  - **Corpus line** (`all Commander-legal c/32643, precon b/652, own a/280`), same pipeline and checker as the deck line;
  - **Deck progress line**, from the compiler's ranking: `Decks (distinct non-basic cards fully supported): Dain W/79, Frodo X/76, Slow Samurai Y/73, Vrondiss Z/77 (was …)`. **The denominators are fixed:** distinct card names in each 100-card list, minus basic lands (Dain 21 basic copies, Frodo 24, Vrondiss 23, Slow Samurai 27). They change only if the user changes a decklist, and the line must then say so. The engine quotes the compiler's latest;
  - **"Magic scenarios to check":** 2–3 game situations in plain Magic terms, chosen from what the slice changed, with the engine's result, e.g. "You equip Bonesplitter to a 1/1 Dwarf and attack. Engine: the Dwarf deals 3 damage." The user, who knows the rules and the decks, answers "that's wrong because…".
- **Generality check (every review; user 2026-11-27):** the goal is a universal Commander engine that plays any card; the decks only order the work. For each new shape, ask: is this the general mechanic, or a special case shaped by one card? A special case passes only with a recorded reason and the general form named for later. Reports carry a **corpus line** beside the deck line.
- **Proportion:** once a month, count feature slices against process/docs slices. If process outnumbers features two months running, cut something. Ask the Second Opinion only about designs that are hard to undo (engine architecture, the DSL schema, the contract). Process docs go ahead on the reviewer's judgement plus the fresh-chat acceptance test.

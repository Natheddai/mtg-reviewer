# Session-start overhaul: v2.3 — APPROVED by the user 2026-11-26 (after four second-opinion rounds)

Reviewer (Claude Opus 5.5), 2026-11-26. Supersedes v1 (`2026-11-26-session-start-overhaul.md`) where they differ. **For user approval.**

## What changed from v1, and why
| v1 | v2.2 | Second opinion's reason |
|---|---|---|
| Reviewer: Project instructions + REVIEWER_START + STATUS in the Project | **Project instructions = a few lines:** "attach and clone `mtg-reviewer`; read `REVIEWER_START.md`, then `REVIEWER_STATUS.md` from there." Both docs live **in git**. The stale Project `HANDOFF.md` and `V06-CONCEPT-RANKING.md` are removed from the Project. | Docs outside git are what went stale. |
| `docs/archive/` with pointers | **No archive folder.** Finished items go to CHANGELOG; anything else removed stays in git history. **Rules never leave Reference.** | Archiving is how a rule gets lost ("never read"). |
| Every moved line's new location listed in the report | **Reviewer runs one script** at review: lines removed from Start/State docs (from the diff) that appear in no other non-CHANGELOG doc, ignoring whitespace and markdown. The output is a short list the reviewer reads, not pass/fail. **No extra work for builders.** | Exact match is too strict; archive moves were invisible. |
| State "replaced, not appended" | Same, but **open items get IDs** (`O-12`). The same reviewer script checks that every ID in the old State is in the new State, closed in CHANGELOG, or marked closed. | A rewrite from memory can silently drop an item. |
| State lists the version and open items | Also **"this slice touches: I6, I19, INT-4"**. The session reads those Reference entries deliberately. | Attention goes where it's pointed. |
| Rule one-liners in Start | **Each one-liner is the exact heading of its Reference entry** (e.g. `I19 — Token creation is a replacement sink`). One wording exists. | Two wordings drift. |
| `CONTRACT.md` in mtg-reviewer | **Dropped.** The engine's `contract/COMPILER_README.md` already describes the contract and reaches the compiler through the relay. | A third repo means one more access step. |
| Checklist: test both routes every session | **git is the required route** for reads and pushes. Test the GitHub plugin only if git fails, and report "unavailable" vs "failed". | Less ceremony; plugin writes are unsafe as a default. |

## The connect-and-verify checklist (final)
At session start, and again after any resume:
1. **Attach and fetch:** `add_repo` your repo (push) + `mtg-reviewer` (read). `git fetch`. Refused → tell the user which repo, and to check the Claude GitHub App row in claude.ai's GitHub settings. Never work around it.
2. **State freshness:** State names the **last code commit it describes** (it can't name its own head). Check that commit is in `origin/main`'s history and that `git log <state-commit>..origin/main` lists only docs commits. **A docs commit** = every file in `git diff --name-only <state-commit>..origin/main` is a `*.md` file or under `reports/` or `rulings/`. Anything else → say State is stale. (The reviewer's STATUS names other repos' heads, so for the reviewer this is a plain comparison.)
3. **Push check:** a dry-run push to the branch you'll actually push to (`git push --dry-run origin HEAD:main`).
4. **CI:** check-runs on the **full** hash of the latest commit that touched code (docs-only heads are skipped by CI). The **`test` workflow** (engine: `ci`) completed with success, **and no run on that commit failed** (the docs-lint run alone never counts). Valid results: success, "skipped (docs only)" for a docs-only head, "not run yet", or the failure. Never a bare "ok".
5. **Fallback, only if 1 or 3 fail:** the GitHub plugin tools. Plugin present but erroring = "failed"; absent = "unavailable". Writing through the plugin is a declared fallback only, with `push_files` as **one commit for the whole slice**, never per-file commits. Afterwards, fetch and confirm the remote head equals the commit the plugin returned, **and** `git diff <local commit> origin/main` is empty (so the tested tree is the pushed tree).
6. **First line of the first reply:** the evidence, not "ok", e.g. `access: State commit 3521737 is an ancestor of head 9f2c1a0 (1 docs commit since), push dry-run ok to main, CI success on 3521737 (2 runs), plugin not needed`.

**Reviewer's version of step 1:** `mtg-reviewer` (push) plus both builder repos (read). Builders keep read access to `mtg-reviewer`, because their rulings and the contract relay come from there.

## Start messages (they load before any repo, so failure instructions exist even when access fails)
**Amended 2026-11-26 (user + Second Opinion):** the builder messages below are replaced by builder instructions that load first. Compiler text (engine: same shape, its own repo and C#):

> You are the Compiler builder for "MTG Everything" (repo Natheddai/mtg-compiler), which turns real Magic: The Gathering card text into the engine's card data, in Python. The Engine builder and the Reviewer work in other chats; you never talk to them directly, and the user relays between you. You never read or edit the engine's code; you use only the contract pack it publishes.
>
> First, before anything else: attach and clone Natheddai/mtg-compiler (push) and Natheddai/mtg-reviewer (read). If either fails, stop and tell the user the repo name and the exact error; they'll check the Claude GitHub App settings. Don't work around it.
>
> Then read CLAUDE.md and follow its start checklist; it tells you what to read next and how to report. The repo is the source of truth: if anything here disagrees with it, the repo wins, and say so.

The evidence-line requirement now lives only in CLAUDE.md (checklist step 6), so it exists only once the overhaul push lands. Original messages, superseded:

Paste one of these as the first message of a fresh chat:
- **Engine:** `start. If you can't attach or clone Natheddai/mtg-engine (or Natheddai/mtg-reviewer), stop and tell me the repo name and the exact error; I'll check the Claude GitHub App settings. Otherwise run the CLAUDE.md access checklist and post its evidence line first.`
- **Compiler:** the same with `Natheddai/mtg-compiler`.
- **Reviewer:** open the chat inside the reviewer Project (its instructions load first) and type `start`.

## Cheap enforcement (one small docs lint per builder repo, its own CI workflow)
- The Start doc (CLAUDE.md) contains **no version number and no commit hash**.
- Every rule one-liner in Start **exactly matches** a heading in its Reference doc, and **not** one marked `Superseded` or `Retired`.
- The lint runs in **its own workflow on every push** (not paths-ignored), because docs-only commits are exactly what it checks.
That's the whole lint: two rules, so no one has to remember either rule. Keep the patterns narrow so rule IDs and dates don't trip them: version = `\b\d+\.\d+\.\d+\b` or `\bv\d+\.\d+\b`; hash = 7–40 hex characters containing at least one digit and at least one letter. An explicit marker `<!-- lint-ok -->` on the line allows the rare legitimate case.

**Retiring a rule:** rules never leave Reference. A retired rule keeps its heading, with one line under it: `Superseded by I23 (2026-12-01)` (or `Retired: <reason> (date)`). Start drops its one-liner. Reference never contradicts itself silently.

## Per role
- **Engine:** CLAUDE.md becomes Start (checklist first, then hard rules as exact headings, then commands and pointers; no version). HANDOFF becomes State (version, head, current ruling, "this slice touches", open items with IDs). Add an ID index at the top of DECISIONS. Add the docs lint.
- **Compiler:** the same. Move C1–C8 to `docs/INVARIANTS.md` with test names; untested ones are listed as owed. Add the docs lint.
- **Reviewer:** `REVIEWER_START.md` (role, checklist with push to mtg-reviewer, review tiers, interpretation policy, relay flow, the model-table rule) and `REVIEWER_STATUS.md` (State, in the same shape as the builders') go into mtg-reviewer. The Project keeps only the short instructions.

## Rollout
1. User approved v2.3 (2026-11-26).
2. Once the current pushes are reviewed: one docs-only slice per builder (no content dropped; the reviewer's removed-lines script is the check). The reviewer moves its own docs into git and trims the Project.
3. **Acceptance:** a fresh chat per role, told only "start", must post the evidence line (step 6) and name the current ruling without help. **Run it twice:** after the docs slice, and again after the first real slice. The second run tests State after a rewrite, which is where drift starts.

# Proposal: session-start overhaul for all three roles

Reviewer (Claude Opus 5.5), 2026-11-26. Status: **superseded by `2026-11-26-session-start-overhaul-v2.md`** (v2.3, approved and applied). History only.

## 1. Goal and constraints
- **Goal:** any fresh chat in any role (Engine builder, Compiler builder, Reviewer) can, in its first few minutes and without help: connect to GitHub and prove it can read and push where it should; know the current state; know the rules that apply to it, without reading history.
- **User constraints:** no strict line limits (a past trim dropped valuable lines); avoid growing complexity; guard against "lost in the middle", i.e. long context where the middle gets less attention.
- **Approach:** no caps. Use **placement rules**: every line lives in the one doc whose job fits it, start docs hold only what a session needs at start, and nothing is deleted, only moved and linked.

## 2. What is wrong today (measured 2026-11-26)
| Problem | Evidence |
|---|---|
| **The reviewer Project's auto-loaded `HANDOFF.md` is two weeks stale** | It describes engine 0.2.16, schema v0.5 and the zip-relay era. A fresh reviewer chat reads it first and is misled. |
| **Facts duplicated across docs drift apart** | The engine's CLAUDE.md said "0.2.19 / v0.5" while HANDOFF said 0.3.x. The version appears in CLAUDE.md, HANDOFF, the contract and the reviewer status. |
| **GitHub access fails in new chats** | Builders and reviewer chats were refused `add_repo`/push several times. Each time it cost a round trip, because no doc says how to check access or what to tell the user. |
| **The compiler has no INVARIANTS.md** | C1–C8 live in CLAUDE.md as a "starter set", promoted to tests partly at best. |
| **History mixed with state** | HANDOFF files carry finished items next to open ones, and REVIEWER_STATUS accumulates findings. |

Current always-read load (words): Engine ≈ 3,600 (CLAUDE 1,021, HANDOFF 997, INVARIANTS 1,605); Compiler ≈ 1,450 (CLAUDE 702, HANDOFF 753). **Size isn't the main problem; staleness and duplication are.**

## 3. Proposed structure (the same three layers for every role)
| Layer | Read when | Contents | Rule |
|---|---|---|---|
| **Start** (`CLAUDE.md` for builders; Project instructions + `REVIEWER_START.md` for the reviewer) | Every session, first | Who you are and what you may touch; the GitHub connect-and-verify checklist (§4); the commands; the hard rules as one-liners, each pointing to its invariant or test; where each other doc is and when to read it | **No state.** No version numbers, heads or open items. If a line would be wrong after the next slice, it doesn't belong here. |
| **State** (`HANDOFF.md`; `REVIEWER_STATUS.md`) | Every session, second | Current version and head; the current ruling and what it asks; open items; next planned slices | **Replaced, not appended.** Each slice rewrites it to the present. Finished items leave in the same commit (to CHANGELOG or archive). |
| **Reference** (`INVARIANTS`, `DECISIONS`, `INTERPRETATIONS`, `ARCHITECTURE`, contract docs, walkthroughs) | On demand, named by the ruling or the task | The full text of rules, decisions and rulings | Append-only with dates; each file has an index at the top (ID → one line), so a session reads the index and then only the entries it needs. |
| **Archive** (`docs/archive/`) | Never, unless a ruling names a file | History | Moving something here leaves a one-line pointer behind. Nothing is deleted. |

**Single source for each fact:** the version and head live only in State. The rules' text lives only in Reference, and Start quotes each rule in one line with its ID. The schema version lives only in the contract, and the others link to it.

**Against "lost in the middle":** the start doc is short because it carries no state or history, not because of a cap. The most important instructions come first (§4 connect-and-verify, then the hard rules) and the pointers come last. State is overwritten, so it never grows a long middle.

## 4. GitHub connect-and-verify checklist (top of every start doc)
Run it at session start, before reading anything else. Each step has an expected result and what to tell the user if it fails.
0. **Two routes, test both.** Route A: the **GitHub plugin tools** (`mcp__github__*`: `get_file_contents`, `list_commits`, `create_or_update_file` / `push_files`, check runs), which use the user's GitHub connection. Route B: `add_repo` + `git clone`/`git push` through the session proxy. Load the plugin tools first (via tool search if they are deferred). Use whichever route works and report both. If git push is refused but the plugin can write, the builder pushes through the plugin (`push_files` with the same commit content) and says so.
1. **Attach:** `add_repo` your repo (builders: push; reviewer: read on the builder repos, push on `mtg-reviewer`), plus `Natheddai/mtg-reviewer` read-only (builders). Refused → tell the user: "Repo X isn't reachable from this chat. In claude.ai → GitHub settings, check that the Claude GitHub App has access to X (the 'Check repository status' row should be green), then start a new chat." Don't work around it.
2. **Clone/fetch:** `git clone --depth 30`. Print `git log -3 --oneline`, then compare it with the head named in State. If it differs, State is stale: say so.
3. **Push check (builders and reviewer, own repo only):** `git push --dry-run origin HEAD:refs/heads/access-check`. Refused → same message as step 1, naming push.
4. **CI read:** `gh api repos/<owner>/<repo>/commits/<head>/check-runs`. If `gh` auth fails, use the session proxy's REST access, and only then tell the user.
5. Report steps 0–4 in one line ("access: plugin read/write ok, git read ok, git push ok, CI ok, head abc1234 = State") as the first line of the first reply.

## 5. Per role
- **Engine:** CLAUDE.md becomes the Start doc (drop the version line; add §4; keep the hard rules as one-liners with IDs). HANDOFF becomes pure State. Add an ID index at the top of DECISIONS (310 lines, 4.5k words: the biggest reference file). INTERPRETATIONS is already indexed by INT-n.
- **Compiler:** the same. Move C1–C8 to `docs/INVARIANTS.md`, each with its test name; any invariant without a test is listed as "owed" (the same pattern as the engine). CLAUDE.md keeps them as one-liners.
- **Reviewer:** in the claude.ai Project, **replace the stale `HANDOFF.md`** with `REVIEWER_START.md` (role, §4 with push on mtg-reviewer, the review procedure, the interpretation policy, the relay flow). `REVIEWER_STATUS.md` becomes pure State (heads, open rulings, next slices, Perchance one-liner). `V06-CONCEPT-RANKING.md` goes to the archive (the compiler's ranking replaces it). mtg-reviewer gets a README index of its rulings and relay folders (it has one).
- **Contract/schema:** one page in mtg-reviewer, `CONTRACT.md`: how an engine release reaches the compiler (relay folder, SHA256SUMS, SOURCE.txt), which files the compiler vendors, and the schema version rule (I13) in one line. Both builders link to it, so it isn't repeated in three places.

## 6. Rollout
1. The user approves (after the second opinion).
2. One docs-only slice per builder: restructure only, no content dropped. The report lists **every moved line's new location** (the guard against a repeat of the earlier lost lines). The reviewer checks it with a script: every non-blank line of the old docs exists in some new doc or in the archive.
3. The reviewer rewrites the Project docs.
4. **Acceptance test:** the user opens one fresh chat per role with only "start". Each must report the §4 access line and the current head and ruling without help. If any fails, fix that doc and retest.

## 7. Open questions (for the second opinion)
See `proposals/2026-11-26-second-opinion-brief.md`.

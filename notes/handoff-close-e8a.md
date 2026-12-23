# Hand-off: closing E8a (engine PR 31), stopped at the 150k cap
Verdict given: **approved** at `b87e790`, merge only if both `test` runs there are green (still running 2026-12-23 09:36 UTC). Not merged; no relay, STATUS or slice-cost line yet. Drafts on this branch: the review file and ruling C8d. No engine code needs rereading.

Left, in order:
1. Both `test` runs green, head still `b87e790`: merge with a merge commit (`sha` pinned). Red: don't merge, report.
2. Rebase this branch on `main`. In the review file replace `MERGESHA` and `CISTATE`. Delete this note.
3. Relay from the merge commit: `relay/engine-contract-0.3.55/` (whole `contract/`, `capabilities.json` renamed `capabilities-0.3.55.json`, SHA256SUMS) and `relay/engine-checkcard-0.3.55/` (from `dist/`, sums checked), each with SOURCE.txt worded as in `0.3.54/`. Keep the 0.3.52 folders while compiler `main` or Play pins them.
4. `REVIEWER_STATUS.md`: engine row (PR 31, 0.3.55, DSL v0.38, PlayerApi 1.11.0, this review; findings 1, 2, 5 to E8b, 3, 4, 6 to the next engine ruling), relay list, compiler row (C8d after C8c), Next 3 (drop E8a; E8b's part 6 can start; add C8d). Run `tools/state_budget.py` (needs `--file` and `--ids`).
5. `notes/slice-costs.md`: E8a (2x, 300k), engine 31, Opus/Opus, review sessions 5 plus this closing one; build sessions "several" per its report (count unknown); 0 yet, nine cards counted when C8d lands.
6. Pull request here, merge on green CI, tell the coordinator E8b's finisher can start.

# Close E9a (delete this file in the last commit)
Verdict: approved; only the `test` jobs on `930f6dc` are open (run 51410775660, and the second run on that head). CI must show `Test_PS15_TargetsRequired_MatchesTheNextRequest` and all 1,000 games passing. A real failure: don't fix, write a fix list here and report. "Cancelled" near 120 minutes: check the annotations, rerun.
1. All green: merge engine PR 33 with a merge commit.
2. On this branch, merge `origin/main` in. Then `bash /mnt/project-files/e9a-merge/relay.sh <merge sha>` (dry run on `930f6dc` worked) and `python3 /mnt/project-files/e9a-merge/close.py <merge sha> <HH:MM> "<CI sentence.>"` (dry run and budget check passed). If C8e merged meanwhile, its STATUS lines may need a hand edit.
3. `state_budget.py` as in CI; PR; merge when its checks pass. Tell the coordinator; E9b may merge main in.

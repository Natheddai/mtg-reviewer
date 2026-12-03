# Reviewer tooling (moved from REVIEWER_STATUS.md, 2026-12-03)

**Reviewer tooling:** `apt-get update && apt-get install -y dotnet-sdk-8.0` works in this sandbox (Ubuntu 24.04). To build engine tests, copy the repo to a scratch folder and run `dotnet restore --source <empty dir>` first (nuget.org is blocked; no packages are needed); then `dotnet relay/engine-checkcard-<ver>/MtgEngine.Tests.dll check-card <file.json>` spot-checks any card JSON (exit 0 pass / 2 unsupported / 1 fail).

Also: the compiler-stage corpus sweep (`scratch/sweep.py` pattern: `corpus_line.load_context`, `universe_of`, `deck_report.judge_card` with the checker off) compares two heads' verdicts in about 6 minutes; code-level ablations go in a scratch copy, running only the targeted tests (`dotnet run --project src/MtgEngine.Tests --no-build -- only <prefix>`).

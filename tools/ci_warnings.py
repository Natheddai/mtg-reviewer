#!/usr/bin/env python3
"""List the CI warnings on a commit that are not already written down.

    python3 tools/ci_warnings.py <owner/repo> <full-sha>

Reads every check-run's annotations and job log, and drops the lines matched by
tools/ci-warnings-known.txt. Exit 0: nothing new. 1: new warnings. 2: could not read.
"""
import json
import pathlib
import re
import subprocess
import sys

WARNING = re.compile(r"\bwarn(ing)?s?\b|deprecat|\bwarning [A-Z]+\d+|\b\w+Warning\b|[1-9]\d* Warning\(s\)", re.I)
KNOWN = pathlib.Path(__file__).with_name("ci-warnings-known.txt")


def api(path):
    done = subprocess.run(["gh", "api", path], capture_output=True, encoding="utf-8", errors="replace")
    return done.stdout if done.returncode == 0 else None


def main(repo, sha):
    known = [re.compile(line) for line in KNOWN.read_text(encoding="utf-8").splitlines()
             if line.strip() and not line.startswith("#")]
    runs, page = [], 1
    while True:
        body = api(f"repos/{repo}/commits/{sha}/check-runs?per_page=100&page={page}&filter=latest")
        if body is None:
            print(f"cannot read check-runs of {repo} {sha}")
            return 2
        batch = json.loads(body)["check_runs"]
        runs += batch
        if len(batch) < 100:
            break
        page += 1
    if not runs:
        print("no check-runs: CI not run on this commit")
        return 2
    new, unread = {}, []
    for run in runs:
        if run["status"] != "completed":
            unread.append(f"{run['name']}: not finished")
            continue
        if run["conclusion"] == "skipped":
            continue
        notes = api(f"repos/{repo}/check-runs/{run['id']}/annotations?per_page=100")
        log = api(f"repos/{repo}/actions/jobs/{run['id']}/logs")
        if notes is None:
            unread.append(f"{run['name']}: annotations")
        if log is None and run["app"]["slug"] == "github-actions":
            unread.append(f"{run['name']}: log")
        lines = [a["message"] for a in json.loads(notes or "[]") if a["annotation_level"] != "notice"]
        lines += [re.sub(r"^\ufeff?[0-9T:.-]+Z ", "", line) for line in (log or "").splitlines()]
        for line in lines:
            line = line.replace("##[warning]", "").strip()
            if WARNING.search(line) and not any(k.search(line) for k in known):
                new.setdefault(line[:300], set()).add(run["name"])
    for line, jobs in new.items():
        print(f"NEW [{', '.join(sorted(jobs))}] {line}")
    for item in unread:
        print(f"NOT READ {item}")
    print(f"{len(runs)} check-runs, {len(new)} new warnings, {len(unread)} not read")
    return 2 if unread else 1 if new else 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))

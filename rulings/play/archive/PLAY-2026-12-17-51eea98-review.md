# Review: mtg-play PR 15, play 0.2.2, bot v1.1 (the Vrondiss seat)

Ruling: `PLAY-2026-12-17-bot-v1-vrondiss.md`. Head `51eea98`. **Verdict: approved; merged as `a395c79`.**

## Checked
- Ruling committed verbatim (`dc8ded0`, byte-equal to reviewer main).
- Order: diagnosis (`0b91bb4`, BOT_V1 §12) before the code change (`3c59d80`). Code frozen at `3c59d80`; `3c59d80..51eea98` touches only ci.yml, HANDOFF, BOT_V1 and the report.
- Seeds (read from the CI job logs, not the report): practice dispatch 50116337297 first seed 2000 (764/1000); old seeds dispatch 50118602590 first seed 0 (774/1000); judging, PR-open run 50126487825 on `1f38912`, first seed 5000, **784/1000, bar met**. One judging run only; the CI change runs the finish line on PR open (not on `synchronize`) and on manual runs that name their seed.
- Code: three general combat rules in `BotV1Combat.cs` (R1 keep-home only when it saves; R2 an attacker the unblocked preview shows leaving is spent either way; R3 keep-home blockers spread over attackers). No deck or card branches; profile changes its version only. Unknown previews still count on the safe side. Equip guard and the 128-preview cap kept.
- Versions: bot-v1 1.1.0, profile default@1.1.0, play 0.2.2.
- CI on head `51eea98`: build-test-run (Ubuntu, Windows), cross-os, docs-lint success on push run 50129466911 and PR run 50129478602; finish line skipped by design.

## Accepted
- R3 was not in the written diagnosis; the builder found it in R1's test and wrote it into §12 before any practice run. Fine.
- The thread ran on Opus, not Sonnet (model can't be set from here). Noted.

## Result
Judging 784/1000 = 78.4% (95% 75.7–80.8%): Dáin 80.4%, Frodo 90.4%, Slow Samurai 81.6%, Vrondiss 61.2%. Milestone 2's finish line is met; the user decides milestone 2 after the user's own audit.

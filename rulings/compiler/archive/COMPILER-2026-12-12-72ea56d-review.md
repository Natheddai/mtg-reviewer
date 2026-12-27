# Compiler review — workflow and test-tool pinning, PR 12

Date: 2026-12-12 · **Builder model: none** (a review verdict; the next compiler slice commits it verbatim first). Reviewer model: Opus. Ruling built: `COMPILER-2026-12-12-ci-hardening.md`. Roadmap: none (the user's 2026-12-12 security check).

**In plain terms:** approved and merged. The compiler's automatic tests now use GitHub add-ons locked to one exact copy each, run with read-only access, and install every Python package at one exact version. Nothing about the cards or the compiler's output changed. Nothing is needed from you.

## Verdict: approved (T0)
- **PR:** https://github.com/Natheddai/mtg-compiler/pull/12, head `72ea56d` (code `383f8e2`), report `reports/2026-12-12-383f8e2.md`. Merged as `25ce404`, guarded on the reviewed head.
- **CI on `72ea56d`:** 7 check-runs, all success: `test (3.10)`, `test (3.13)`, `corpus-line` on the push and pull_request runs, `lint`.
- **Verbatim:** both rulings equal `mtg-reviewer` `main`.
- **Pins re-resolved (reviewer, `git ls-remote` on each action's repository):** `actions/checkout` v4.4.0 = v4 = `11d5960a…7262`; `actions/setup-python` v5.6.0 = v5 = `a26af69b…7065`; `actions/setup-dotnet` v4.3.1 = v4 = `67a3573c…3ce9`. All lightweight tags, all match the workflows. `permissions: contents: read` in both workflows; no updater added.
- **Packages:** 15 lines at `==` with markers; the four spot-checked versions exist on PyPI. `pytest` 2310 → 2311 passed on 3.10 and 3.13 (the new pin test), 0 skipped; outputs unchanged (`prepush.sh` clean, `git diff -- output` empty).
- **Ablation (reviewer):** `pytest==9.2.0` → `pytest>=7` fails `test_requirements_pin_every_package_exactly`; restored, 6 passed.

## The builder's two points
1. **Version:** the ruling's "a patch version" was wrong for this repo: `test_pyproject_version_matches_engine_pin` ties the compiler version to `ENGINE_VERSION`. Keeping 0.3.37 is right; no change.
2. **colorama (Windows only):** keep it. It pins the one package pytest adds on Windows; CI doesn't run Windows, so it is untested there, which is acceptable for a test-only package.
- **Model:** built on Opus where Sonnet was ruled. Recorded; no effect.

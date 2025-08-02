PR Size Guard

Small solo utility to help enforce reasonable pull request sizes across repos. It provides:

- A simple CLI to analyze a local git repo and report lines changed per PR.
- A lightweight GitHub Action (no build) to fail checks when PRs exceed a threshold.
- A pre-commit style script to warn locally before pushing giant diffs.

This repo focuses on incremental, realistic commits and doesn’t require running builds.

Planned pieces:
- `pr_size_guard/cli.py` for local checks
- `.github/workflows/pr-size-guard.yml` for PR enforcement
- `scripts/` for local helpers (pre-push hook sample)
- Basic tests to document expectations

Usage

- Local: `PR_SIZE_LIMIT=500 pr-size-guard` (compares `origin/main...HEAD`)
- CI: workflow runs on PRs and fails if changed lines exceed the limit.

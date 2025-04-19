#!/usr/bin/env python3
import os
import subprocess
import sys
from . import analyze_diff, format_report


def run(cmd):
    return subprocess.check_output(cmd, text=True).strip()


def main():
    limit = int(os.environ.get("PR_SIZE_LIMIT", "600"))
    base = os.environ.get("PR_BASE", "origin/main")
    head = os.environ.get("PR_HEAD", "HEAD")

    try:
        diff = run(["git", "diff", f"{base}...{head}"])
    except subprocess.CalledProcessError:
        # fallback to last merge-base
        merge_base = run(["git", "merge-base", base, head])
        diff = run(["git", "diff", f"{merge_base}..{head}"])

    stats = analyze_diff(diff)
    report = format_report(stats, limit)
    print(report)
    if stats["changed"] > limit:
        sys.exit(2)


if __name__ == "__main__":
    main()


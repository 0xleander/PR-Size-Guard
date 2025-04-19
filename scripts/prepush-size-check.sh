#!/usr/bin/env bash
set -euo pipefail
LIMIT="${PR_SIZE_LIMIT:-600}"
BASE="${PR_BASE:-origin/main}"
HEAD="${PR_HEAD:-HEAD}"

DIFF=$(git diff "$BASE...$HEAD")
ADDED=$(printf "%s" "$DIFF" | grep -E '^\+' | grep -vE '^\+\+\+' | wc -l | xargs)
REMOVED=$(printf "%s" "$DIFF" | grep -E '^-' | grep -vE '^---' | wc -l | xargs)
CHANGED=$((ADDED + REMOVED))

echo "[pre-push] changed lines: $CHANGED (limit $LIMIT)"
if [ "$CHANGED" -gt "$LIMIT" ]; then
  echo "Large push detected. Consider splitting into smaller commits." >&2
  exit 1
fi

exit 0


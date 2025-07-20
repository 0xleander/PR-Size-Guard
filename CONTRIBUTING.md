Development workflow

- Use small, reviewable commits.
- Keep commit messages factual, describe intent and scope.
- Prefer splitting mechanical changes from logic.

Local PR size check

- Optional: add `scripts/prepush-size-check.sh` as a pre-push hook.
- Tweak `PR_SIZE_LIMIT` to your tolerance.


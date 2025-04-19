__all__ = ["analyze_diff", "format_report"]

def analyze_diff(diff_text: str) -> dict:
    added = 0
    removed = 0
    files = 0
    for line in diff_text.splitlines():
        if line.startswith("+++") or line.startswith("---"):
            continue
        if line.startswith("diff --git"):
            files += 1
        elif line.startswith("+") and not line.startswith("+++"):
            added += 1
        elif line.startswith("-") and not line.startswith("---"):
            removed += 1
    return {"files": files, "added": added, "removed": removed, "changed": added + removed}

def format_report(stats: dict, limit: int) -> str:
    status = "OK" if stats["changed"] <= limit else "OVER LIMIT"
    return (
        f"Files: {stats['files']} | +{stats['added']} -{stats['removed']} | "
        f"Changed: {stats['changed']} | Limit: {limit} | {status}"
    )


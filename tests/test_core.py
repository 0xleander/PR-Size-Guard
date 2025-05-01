from pr_size_guard import analyze_diff, format_report


def test_analyze_basic():
    diff = """
diff --git a/a.txt b/a.txt
--- a/a.txt
+++ b/a.txt
 line
+add
-del
""".strip()
    stats = analyze_diff(diff)
    assert stats["files"] == 1
    assert stats["added"] == 1
    assert stats["removed"] == 1
    assert stats["changed"] == 2


def test_format_report():
    report = format_report({"files": 2, "added": 10, "removed": 3, "changed": 13}, 15)
    assert "OK" in report


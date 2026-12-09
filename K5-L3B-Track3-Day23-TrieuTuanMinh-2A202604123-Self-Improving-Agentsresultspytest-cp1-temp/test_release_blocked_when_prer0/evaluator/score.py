"""Evaluate a policy-approved patch with independent tests and redact failures."""
from pathlib import Path

from harness.sandbox import TestResult, run_tests


def score(source, hidden_path: Path, timeout=10):
    test = hidden_path.read_text(encoding="utf-8")
    result = run_tests(source, {"test_hidden.py": test}, timeout)
    return score_result(result)


def score_result(result: TestResult):
    tags = sorted({node.split("::test_")[-1].rsplit("_", 1)[0] for node in result.failed})
    if result.timed_out:
        return False, True, "Bộ test vượt thời gian", ["timeout"]
    if result.error:
        return False, True, "Bộ test không thực thi đầy đủ", ["test_error"]
    if result.passed:
        return True, False, "Đạt toàn bộ test", []
    return False, False, "Trượt ca biên", tags

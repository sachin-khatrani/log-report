import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_criterion_1_report_is_a_json_object():
    """instruction.md #1: /app/report.json exists, is non-empty, and contains a single JSON object."""
    data = _load_report()
    assert isinstance(data, dict), "report.json must contain a JSON object"


def test_criterion_2_report_has_required_fields():
    """instruction.md #2: the object includes total_requests, unique_ips, and top_path."""
    data = _load_report()
    for field in ("total_requests", "unique_ips", "top_path"):
        assert field in data, f"report.json missing '{field}'"


def test_criterion_3_total_requests_is_correct():
    """instruction.md #3: total_requests is an integer count of non-blank log lines."""
    data = _load_report()
    assert isinstance(data["total_requests"], int), "total_requests must be an integer"
    assert data["total_requests"] == 6, (
        f"expected total_requests=6, got {data['total_requests']!r}"
    )


def test_criterion_4_unique_ips_is_correct():
    """instruction.md #4: unique_ips is an integer count of distinct client IP addresses."""
    data = _load_report()
    assert isinstance(data["unique_ips"], int), "unique_ips must be an integer"
    assert data["unique_ips"] == 3, (
        f"expected unique_ips=3, got {data['unique_ips']!r}"
    )


def test_criterion_5_top_path_is_correct():
    """instruction.md #5: top_path is a string, the single most frequently requested path."""
    data = _load_report()
    assert isinstance(data["top_path"], str), "top_path must be a string"
    assert data["top_path"] == "/index.html", (
        f"expected top_path='/index.html', got {data['top_path']!r}"
    )

"""Verify /app/report.json against the fixed fixture log (/app/access.log).

There is exactly one test per numbered success criterion in instruction.md.
The fixture log never changes, so the correct summary is known exactly:
6 requests, 3 distinct client IPs (192.168.0.1, 192.168.0.2, 10.0.0.5), and
/index.html is the most requested path (3 hits vs. /about.html 2, /api/login 1).
"""

import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report() -> dict:
    """Shared setup: load and JSON-parse the report so value checks can read it."""
    assert REPORT_PATH.exists(), "no /app/report.json found"
    return json.loads(REPORT_PATH.read_text())


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and contains a single valid JSON object."""
    assert REPORT_PATH.exists(), "no /app/report.json found"
    text = REPORT_PATH.read_text()
    assert text.strip(), "/app/report.json is empty"
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise AssertionError(f"/app/report.json is not valid JSON: {exc}")
    assert isinstance(data, dict), "report.json must be a single JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of requests in access.log (6)."""
    got = _load_report().get("total_requests")
    assert got == 6, f"expected total_requests=6, got {got!r}"


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs in access.log (3)."""
    got = _load_report().get("unique_ips")
    assert got == 3, f"expected unique_ips=3, got {got!r}"


def test_top_path():
    """Criterion 4: top_path equals the most frequently requested path in access.log (/index.html)."""
    got = _load_report().get("top_path")
    assert got == "/index.html", f"expected top_path='/index.html', got {got!r}"

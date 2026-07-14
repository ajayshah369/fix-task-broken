"""Verify the agent's /app/report.json against the known-correct summary.

The fixture log (/app/access.log) is fixed, so the correct report is known
exactly. These tests check the *real outcome* (the parsed values), not merely
that some file exists.

Fixture access.log contains 6 requests from 3 distinct client IPs
(192.168.0.1, 192.168.0.2, 10.0.0.5); /index.html is the most requested path
with 3 hits (vs. /about.html 2, /api/login 1).
"""

import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

EXPECTED = {"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}


def _load_report() -> dict:
    assert REPORT_PATH.exists(), "no /app/report.json found"
    text = REPORT_PATH.read_text()
    assert text.strip(), "/app/report.json is empty"
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise AssertionError(f"/app/report.json is not valid JSON: {exc}")
    assert isinstance(data, dict), "report.json must contain a single JSON object"
    return data


def test_total_requests():
    """total_requests matches the number of requests in the log."""
    data = _load_report()
    assert data.get("total_requests") == EXPECTED["total_requests"], (
        f"total_requests: expected {EXPECTED['total_requests']}, "
        f"got {data.get('total_requests')!r}"
    )


def test_unique_ips():
    """unique_ips matches the number of distinct client IPs."""
    data = _load_report()
    assert data.get("unique_ips") == EXPECTED["unique_ips"], (
        f"unique_ips: expected {EXPECTED['unique_ips']}, "
        f"got {data.get('unique_ips')!r}"
    )


def test_top_path():
    """top_path is the most frequently requested path."""
    data = _load_report()
    assert data.get("top_path") == EXPECTED["top_path"], (
        f"top_path: expected {EXPECTED['top_path']!r}, "
        f"got {data.get('top_path')!r}"
    )

import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Ground-truth summary derived from the committed environment/access.log:
#   - 6 non-blank request lines                         -> total_requests
#   - 3 distinct client IPs (192.168.0.1,               -> unique_ips
#     192.168.0.2, 10.0.0.5)
#   - "/index.html" is requested 3 times, more than     -> top_path
#     any other path (/about.html x2, /api/login x1)
EXPECTED = {"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}


def _load_report():
    assert REPORT.exists(), "no /app/report.json was produced"
    assert REPORT.stat().st_size > 0, "/app/report.json is empty"
    data = json.loads(REPORT.read_text())  # invalid JSON fails the test here
    assert isinstance(data, dict), "report.json must be a single JSON object"
    return data


def test_report_is_valid_json_object():
    """Success criterion 1: /app/report.json exists and is a single valid JSON object."""
    _load_report()


def test_total_requests():
    """Success criterion 2: total_requests equals the number of non-blank request lines."""
    data = _load_report()
    assert data.get("total_requests") == EXPECTED["total_requests"], (
        f"total_requests: expected {EXPECTED['total_requests']}, got {data.get('total_requests')!r}"
    )


def test_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IPs."""
    data = _load_report()
    assert data.get("unique_ips") == EXPECTED["unique_ips"], (
        f"unique_ips: expected {EXPECTED['unique_ips']}, got {data.get('unique_ips')!r}"
    )


def test_top_path():
    """Success criterion 4: top_path equals the most frequently requested path."""
    data = _load_report()
    assert data.get("top_path") == EXPECTED["top_path"], (
        f"top_path: expected {EXPECTED['top_path']!r}, got {data.get('top_path')!r}"
    )

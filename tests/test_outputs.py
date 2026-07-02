"""Verifier for the log-report task.

Grades /app/report.json against values recomputed from /app/access.log, so a
no-op agent (no report) fails and any report with wrong numbers fails too.
There is exactly one test per numbered success criterion in instruction.md.
"""

import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")

_REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS) (\S+) ')


def _expected():
    """Recompute (total_requests, unique_ips, winning paths) from the log."""
    paths, ips, total = Counter(), set(), 0
    for line in LOG.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = _REQUEST_RE.search(line)
        if m:
            paths[m.group(1)] += 1
    max_count = max(paths.values())
    winners = {p for p, c in paths.items() if c == max_count}
    return total, len(ips), winners


def _report():
    """Load /app/report.json as a dict (assumes criterion 1 already holds)."""
    return json.loads(REPORT.read_text())


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and is a single valid JSON object."""
    assert REPORT.exists(), "no /app/report.json found"
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict), "report must be a single JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of non-empty log lines."""
    total, _, _ = _expected()
    assert _report()["total_requests"] == total, (
        f"total_requests wrong, expected {total}"
    )


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs."""
    _, unique, _ = _expected()
    assert _report()["unique_ips"] == unique, (
        f"unique_ips wrong, expected {unique}"
    )


def test_top_path():
    """Criterion 4: top_path is the most frequently requested path."""
    _, _, winners = _expected()
    assert _report()["top_path"] in winners, (
        f"top_path wrong, expected one of {sorted(winners)}"
    )

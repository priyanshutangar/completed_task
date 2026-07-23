import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

# Ground truth computed independently from environment/access.log:
# 6 total lines, 3 distinct IPs (192.168.0.1, 192.168.0.2, 10.0.0.5),
# path counts: /index.html=3, /about.html=2, /api/login=1
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    text = REPORT_PATH.read_text()
    assert text.strip(), "report.json is empty"
    return json.loads(text)


def test_criterion_1_valid_json_with_exact_keys():
    """Criterion 1: report.json is valid JSON with exactly total_requests, unique_ips, top_path."""
    data = _load_report()
    assert isinstance(data, dict), "report.json must contain a JSON object"
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"expected exactly the keys total_requests, unique_ips, top_path, got {sorted(data.keys())}"
    )


def test_criterion_2_total_requests():
    """Criterion 2: total_requests equals the exact count of request lines in access.log."""
    data = _load_report()
    assert data["total_requests"] == EXPECTED_TOTAL_REQUESTS, (
        f"expected total_requests={EXPECTED_TOTAL_REQUESTS}, got {data['total_requests']}"
    )


def test_criterion_3_unique_ips():
    """Criterion 3: unique_ips equals the exact count of distinct client IPs."""
    data = _load_report()
    assert data["unique_ips"] == EXPECTED_UNIQUE_IPS, (
        f"expected unique_ips={EXPECTED_UNIQUE_IPS}, got {data['unique_ips']}"
    )


def test_criterion_4_top_path():
    """Criterion 4: top_path equals the most-requested path in the log."""
    data = _load_report()
    assert data["top_path"] == EXPECTED_TOP_PATH, (
        f"expected top_path={EXPECTED_TOP_PATH!r}, got {data['top_path']!r}"
    )

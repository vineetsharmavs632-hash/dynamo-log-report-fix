import json
from pathlib import Path


def load_report():
    report = Path("/app/report.json")
    assert report.exists(), "report.json not found"

    with report.open() as f:
        return json.load(f)


def test_total_requests():
    """Verify instruction criterion: report contains the total number of requests."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Verify instruction criterion: report contains the number of unique client IPs."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Verify instruction criterion: report contains the most requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"

import json
from pathlib import Path


def test_report_exists():
    """Success criterion: Save the findings as a JSON file at /app/out.json."""
    assert Path("/app/out.json").exists(), "Expected /app/out.json to be created."


def test_total_requests():
    """Success criterion: Report the total number of requests."""
    with open("/app/out.json") as f:
        report = json.load(f)

    assert report["total_requests"] == 6


def test_unique_clients():
    """Success criterion: Report the number of unique client IP addresses."""
    with open("/app/out.json") as f:
        report = json.load(f)

    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion: Report the most frequently requested path."""
    with open("/app/out.json") as f:
        report = json.load(f)

    assert report["top_path"] == "/index.html"
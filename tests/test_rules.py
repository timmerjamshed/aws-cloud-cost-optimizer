import json
from pathlib import Path
from cost_guard.rules import analyze_inventory


def load_sample():
    path = Path("sample_data/inventory.json")
    return json.loads(path.read_text())


def test_expected_findings():
    inventory = load_sample()
    findings = analyze_inventory(inventory)

    assert len(findings) == 6


def test_missing_cpu_is_not_zero():
    inventory = load_sample()
    findings = analyze_inventory(inventory)

    missing_cpu = [
        item for item in findings
        if item["resource"] == "i-0abc1234567890004"
    ]

    assert len(missing_cpu) == 1
    assert missing_cpu[0]["severity"] == "REVIEW"


def test_unattached_volume_detection():
    inventory = load_sample()
    findings = analyze_inventory(inventory)

    volumes = [
        item for item in findings
        if item["type"] == "EBS"
    ]

    assert len(volumes) == 1
    assert volumes[0]["resource"] == "vol-001"

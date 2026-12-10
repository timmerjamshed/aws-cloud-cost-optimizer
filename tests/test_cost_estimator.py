import json
from pathlib import Path

from cost_guard.rules import analyze_inventory
from cost_guard.cost_estimator import estimate_review_costs


def test_estimated_review_costs():
    inventory = json.loads(
        Path("sample_data/inventory.json").read_text()
    )

    findings = analyze_inventory(inventory)
    estimates = estimate_review_costs(inventory, findings)

    assert len(estimates) == 2

    ebs = next(item for item in estimates if item["type"] == "EBS")
    eip = next(
        item for item in estimates if item["type"] == "ELASTIC_IP"
    )

    assert ebs["estimated_monthly_cost_usd"] == 2.40
    assert eip["estimated_monthly_cost_usd"] == 3.65

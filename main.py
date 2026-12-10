
import json
from pathlib import Path

from cost_guard.rules import analyze_inventory
from cost_guard.reports import generate_reports
from cost_guard.cost_estimator import estimate_review_costs


def main():
    # Load sample AWS inventory
    inventory_path = Path("sample_data/inventory.json")
    inventory = json.loads(inventory_path.read_text())

    # Analyze resources and detect cost-review candidates
    findings = analyze_inventory(inventory)

    # Estimate illustrative costs for selected findings
    estimates = estimate_review_costs(inventory, findings)

    print("\nAWS COST GUARD")
    print("=" * 40)
    print("Mode: DEMO DATA")

    # Count all inspected resources
    resource_types = [
        "ec2",
        "ebs_volumes",
        "snapshots",
        "elastic_ips",
        "s3_buckets",
        "rds_instances"
    ]

    total_resources = sum(
        len(inventory.get(key, []))
        for key in resource_types
    )

    print("Resources inspected:", total_resources)
    print("Findings detected:", len(findings))
    print("Cost estimates generated:", len(estimates))

    # Display illustrative monthly cost estimate
    estimated_total = sum(
        item["estimated_monthly_cost_usd"]
        for item in estimates
    )

    print(f"Illustrative monthly cost: ${estimated_total:.2f} USD")

    # Display individual cost estimates
    print("\nCOST ESTIMATES")
    print("-" * 40)

    for item in estimates:
        print(
            f"{item['type']} | {item['resource']} | "
            f"${item['estimated_monthly_cost_usd']:.2f}/month"
        )

    print("\nNOTE: These are illustrative estimates,")
    print("not actual AWS prices or guaranteed savings.")

    # Generate JSON, CSV and HTML findings reports
    generate_reports(inventory, findings)

    print("\nReports generated successfully:")
    print("- reports/findings.json")
    print("- reports/findings.csv")
    print("- reports/report.html")


if __name__ == "__main__":
    main()


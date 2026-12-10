"""
Illustrative cost estimates for resources flagged for review.

These rates are examples for demonstrating the calculation.
They are NOT live AWS prices or guaranteed savings.
"""

EXAMPLE_RATES = {
    "ebs_per_gb_month": 0.08,
    "unassociated_eip_per_month": 3.65
}


def estimate_review_costs(inventory, findings):
    estimates = []

    volumes = {
        volume["id"]: volume
        for volume in inventory.get("ebs_volumes", [])
    }

    elastic_ips = {
        address["public_ip"]: address
        for address in inventory.get("elastic_ips", [])
    }

    for finding in findings:
        resource = finding["resource"]
        resource_type = finding["type"]

        if resource_type == "EBS" and resource in volumes:
            size_gb = volumes[resource]["size_gb"]
            monthly = size_gb * EXAMPLE_RATES["ebs_per_gb_month"]

            estimates.append({
                "resource": resource,
                "type": "EBS",
                "estimated_monthly_cost_usd": round(monthly, 2),
                "basis": (
                    f"{size_gb} GB x "
                    f"${EXAMPLE_RATES['ebs_per_gb_month']}/GB-month "
                    "(illustrative rate)"
                )
            })

        elif resource_type == "ELASTIC_IP" and resource in elastic_ips:
            monthly = EXAMPLE_RATES["unassociated_eip_per_month"]

            estimates.append({
                "resource": resource,
                "type": "ELASTIC_IP",
                "estimated_monthly_cost_usd": round(monthly, 2),
                "basis": (
                    f"${monthly}/month (illustrative flat assumption)"
                )
            })

    return estimates

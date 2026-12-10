def analyze_inventory(inventory):
    findings = []

    # 1. Underutilized running EC2 instances
    for instance in inventory.get("ec2", []):
        cpu = instance.get("avg_cpu_7d")

        if instance.get("state") == "running" and cpu is not None:
            if cpu < 5:
                findings.append({
                    "resource": instance["id"],
                    "type": "EC2",
                    "severity": "HIGH",
                    "finding": "Very low average CPU utilization",
                    "evidence": f"7-day average CPU: {cpu}%"
                })

        elif instance.get("state") == "running" and cpu is None:
            findings.append({
                "resource": instance["id"],
                "type": "EC2",
                "severity": "REVIEW",
                "finding": "CPU metrics unavailable",
                "evidence": "Insufficient CloudWatch data; utilization unknown"
            })

    # 2. Unattached EBS volumes
    for volume in inventory.get("ebs_volumes", []):
        if volume.get("state") == "available" and volume.get("attachments", 0) == 0:
            findings.append({
                "resource": volume["id"],
                "type": "EBS",
                "severity": "HIGH",
                "finding": "Unattached EBS volume",
                "evidence": f"Volume size: {volume['size_gb']} GB"
            })

    # 3. Old EBS snapshots
    for snapshot in inventory.get("snapshots", []):
        if snapshot.get("age_days", 0) > 30:
            findings.append({
                "resource": snapshot["id"],
                "type": "SNAPSHOT",
                "severity": "REVIEW",
                "finding": "Snapshot older than 30 days",
                "evidence": f"Snapshot age: {snapshot['age_days']} days"
            })

    # 4. Unassociated Elastic IPs
    for address in inventory.get("elastic_ips", []):
        if not address.get("associated", False):
            findings.append({
                "resource": address.get("public_ip", "unknown"),
                "type": "ELASTIC_IP",
                "severity": "HIGH",
                "finding": "Unassociated Elastic IP",
                "evidence": "Address is not associated with an instance"
            })

    return findings

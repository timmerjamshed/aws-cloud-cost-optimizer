
# AWS Cost Guard

A Python-based FinOps automation tool that analyzes AWS resource inventory and identifies potential cloud cost-optimization opportunities.

## Features

- Analyzes EC2 instances and identifies potentially underutilized resources.
- Detects unattached EBS volumes.
- Flags older EBS snapshots for review.
- Identifies unassociated Elastic IP addresses.
- Generates illustrative monthly cost estimates for selected resources.
- Produces JSON, CSV, and HTML reports.
- Includes automated tests using pytest.

## Project Structure

```text
aws-cost-guard/
├── cost_guard/
│   ├── __init__.py
│   ├── rules.py
│   ├── cost_estimator.py
│   └── reports.py
├── sample_data/
│   └── inventory.json
├── tests/
│   ├── test_rules.py
│   └── test_cost_estimator.py
├── reports/
│   ├── findings.json
│   ├── findings.csv
│   └── report.html
├── main.py
├── pytest.ini
└── README.md

```

## Architecture Diagram

The following diagram illustrates how AWS Cost Guard processes inventory data and generates reports.

```mermaid
flowchart TD
    A["Sample AWS Inventory<br/>inventory.json"] --> B["Main Application<br/>main.py"]
    B --> C["Detection Engine<br/>rules.py"]
    B --> D["Cost Estimator<br/>cost_estimator.py"]
    C --> E["Cost Review Findings"]
    D --> F["Illustrative Cost Estimates"]
    E --> G["Report Generator<br/>reports.py"]
    F --> G
    G --> H["JSON Report"]
    G --> I["CSV Report"]
    G --> J["HTML Report"]

    K["Automated Tests<br/>pytest"] -.-> C
    K -.-> D

## Requirements

- Python 3.10 or later
- pytest

## Run the Project

Clone the repository or download the project files.

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install pytest:

```bash
pip install pytest
```

Run the application:

```bash
python main.py
```

Run automated tests:

```bash
pytest -v
```

## Generated Reports

The application generates:

- `reports/findings.json` — structured findings.
- `reports/findings.csv` — spreadsheet-friendly findings.
- `reports/report.html` — browser-readable findings report.

## Current Scope and Limitations

This version operates on simulated AWS inventory data. It does not connect to a live AWS account.

Cost estimates use illustrative example rates and must not be treated as actual AWS prices or guaranteed savings.

The application identifies resources for human review. It does not automatically stop, delete, or modify AWS resources.

## Future Improvements

- Integrate AWS APIs using Boto3 and read-only IAM permissions.
- Retrieve actual resource metrics from Amazon CloudWatch.
- Improve cost estimates using current AWS pricing data.
- Add scheduled inventory analysis.
- Add more resource-level optimization rules.

## Technologies

Python | AWS Concepts | FinOps | Linux | pytest | JSON | CSV | HTML

## Disclaimer

This project is an educational and portfolio demonstration. Review all findings before taking action on real cloud resources.

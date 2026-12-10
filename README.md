
# AWS Cloud Cost Optimizer

### Python-Based FinOps Automation | AWS Resource Analysis | Cloud Cost Optimization

AWS Cloud Cost Optimizer is a modular Python-based FinOps tool that analyzes AWS resource inventory, identifies potential cost-optimization opportunities, estimates illustrative monthly costs, and generates structured reports.

The project demonstrates how cloud infrastructure analysis can be automated using Python, modular application design, rule-based detection, automated testing, and report generation.

> **Current release: Demo-data MVP**
>
> This version uses simulated AWS inventory. Live AWS API integration is planned for a future release. Cost estimates are illustrative, not actual AWS billing data or guaranteed savings.

---

## 1. The Problem

Cloud environments can accumulate resources that are no longer needed or are not being efficiently utilized.

Examples include:

- Underutilized EC2 instances.
- Unattached EBS volumes.
- Older EBS snapshots requiring review.
- Unassociated Elastic IP addresses.

Without regular reviews, these resources can contribute to unnecessary cloud expenditure.

AWS Cloud Cost Optimizer demonstrates an automated approach to identifying these resources and producing findings that infrastructure teams can investigate.

## 2. Project Objectives

- Automate basic cloud resource inventory analysis.
- Identify potential cost-optimization opportunities.
- Apply configurable resource-detection rules.
- Estimate illustrative costs for selected resources.
- Generate reports in multiple formats.
- Validate application logic through automated tests.
- Build a foundation for future AWS API integration.

## 3. Key Features

| Feature | Description |
|---|---|
| EC2 analysis | Identifies running instances with low CPU utilization. |
| Missing metrics handling | Flags missing CPU metrics for review instead of treating them as zero. |
| EBS analysis | Detects unattached EBS volumes. |
| Snapshot review | Flags snapshots older than 30 days for investigation. |
| Elastic IP analysis | Identifies unassociated Elastic IP addresses. |
| Cost estimation | Calculates illustrative monthly costs for selected findings. |
| JSON reporting | Generates structured machine-readable findings. |
| CSV reporting | Exports findings for spreadsheet analysis. |
| HTML reporting | Produces a browser-readable report. |
| Automated testing | Uses pytest to validate detection and estimation logic. |

## 4. Architecture

The application uses a modular architecture that separates resource analysis, cost estimation, and report generation.

```mermaid
flowchart TD
    A["Sample AWS Inventory<br/>inventory.json"] --> B["Application Entry Point<br/>main.py"]

    B --> C["Detection Engine<br/>rules.py"]
    B --> D["Cost Estimator<br/>cost_estimator.py"]

    C --> E["Resource Findings"]
    D --> F["Illustrative Cost Estimates"]

    E --> G["Report Generator<br/>reports.py"]
    F --> G

    G --> H["JSON Report"]
    G --> I["CSV Report"]
    G --> J["HTML Report"]

    K["Automated Tests<br/>pytest"] -.-> C
    K -.-> D
```

### Application Components

**main.py**

Acts as the application entry point. Loads inventory data, executes analysis, calculates estimates, and generates reports.

**cost_guard/rules.py**

Contains the detection logic used to identify resources requiring cost review.

**cost_guard/cost_estimator.py**

Calculates illustrative monthly costs for selected flagged resources.

**cost_guard/reports.py**

Generates JSON, CSV, and HTML reports.

**tests/**

Contains automated tests for detection rules and cost-estimation functionality.

## 5. Detection Logic

The current implementation includes the following review conditions:

| Resource | Detection condition | Priority |
|---|---|---|
| EC2 | Running instance with average CPU below 5% | HIGH |
| EC2 | Missing CPU metrics | REVIEW |
| EBS | Volume without an attachment | HIGH |
| Snapshot | Snapshot older than 30 days | REVIEW |
| Elastic IP | Address without an association | HIGH |

These findings are recommendations for investigation, not automatic instructions to modify infrastructure.

## 6. Illustrative Cost Estimation

The current cost estimator demonstrates how selected findings can be translated into approximate monthly cost figures.

Example assumptions:

| Resource | Example assumption |
|---|---:|
| EBS storage | $0.08 per GB-month |
| Unassociated Elastic IP | $3.65 per month |

Example calculation:

- Unattached EBS volume: 30 GB × $0.08 = $2.40/month.
- Unassociated Elastic IP: $3.65/month.
- Combined illustrative estimate: $6.05/month.

These are demonstration assumptions, not verified current AWS prices, actual charges, or guaranteed savings.

## 7. Sample Execution

Run the application:

```bash
python main.py
```

Example output:

```text
AWS COST GUARD
========================================
Mode: DEMO DATA

Resources inspected: 13
Findings detected: 6
Cost estimates generated: 2
Illustrative monthly cost: $6.05 USD

COST ESTIMATES
----------------------------------------
EBS | vol-001 | $2.40/month
ELASTIC_IP | 203.0.113.10 | $3.65/month

NOTE: These are illustrative estimates,
not actual AWS prices or guaranteed savings.

Reports generated successfully:
- reports/findings.json
- reports/findings.csv
- reports/report.html
```

## 8. Project Structure

```text
aws-cost-guard/
│
├── cost_guard/
│   ├── __init__.py
│   ├── rules.py
│   ├── cost_estimator.py
│   └── reports.py
│
├── sample_data/
│   └── inventory.json
│
├── tests/
│   ├── test_rules.py
│   └── test_cost_estimator.py
│
├── reports/
│   ├── findings.json
│   ├── findings.csv
│   └── report.html
│
├── main.py
├── pytest.ini
├── .gitignore
└── README.md
```

## 9. Installation and Usage

### Requirements

- Python 3.10+
- Linux, macOS, or Windows
- pip
- pytest for running tests

### Clone the Repository

```bash
git clone https://github.com/timmerjamshed/aws-cloud-cost-optimizer.git

cd aws-cloud-cost-optimizer
```

### Create a Virtual Environment

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install pytest
```

### Run the Application

```bash
python main.py
```

### Run Automated Tests

```bash
pytest -v
```

## 10. Testing

The project includes automated tests covering:

- Expected resource findings.
- Handling of missing CPU metrics.
- Detection of unattached EBS volumes.
- Illustrative cost-estimation calculations.

Current test result:

**4 tests passed.**

## 11. Generated Reports

After execution, the application creates:

| File | Purpose |
|---|---|
| findings.json | Structured resource findings. |
| findings.csv | Spreadsheet-compatible findings. |
| report.html | Human-readable HTML report. |

The generated reports are stored in the `reports/` directory.

## 12. Technology Stack

- **Language:** Python
- **Cloud Platform:** AWS concepts and resource inventory
- **Cloud Economics:** FinOps principles
- **Operating System:** Linux / Ubuntu
- **Testing:** pytest
- **Data Formats:** JSON and CSV
- **Reporting:** HTML
- **Version Control:** Git and GitHub

## 13. Security and Operational Considerations

The application is designed to identify resources for human review.

It does not automatically stop, delete, or modify cloud resources.

A future live AWS integration should use:

- Least-privilege IAM permissions.
- Read-only access wherever possible.
- Secure credential handling.
- CloudWatch metrics with appropriate time coverage.
- Verified AWS pricing information.

AWS credentials, access keys, and tokens must never be committed to the repository.

## 14. Current Limitations

This release uses simulated inventory rather than live AWS API data.

The current cost estimator only covers selected EBS volume and Elastic IP findings.

It does not currently calculate actual AWS bills, S3 storage costs, RDS costs, or snapshot storage charges.

The tool is an educational and portfolio MVP, not a production billing or remediation platform.

## 15. Roadmap

Planned improvements:

- [ ] Integrate AWS resource discovery using Boto3.
- [ ] Add secure read-only IAM integration.
- [ ] Retrieve resource metrics from CloudWatch.
- [ ] Improve estimates using AWS pricing data.
- [ ] Add Docker containerization.
- [ ] Implement GitHub Actions CI testing.
- [ ] Add scheduled inventory analysis.
- [ ] Expand resource detection and reporting.

## 16. About This Project

AWS Cloud Cost Optimizer is a hands-on cloud automation portfolio project focused on Python, Linux, AWS infrastructure concepts, and FinOps.

It demonstrates practical skills in infrastructure analysis, automation, modular Python development, testing, and technical documentation.

**Author:** Timmer Jamshed

**GitHub:** https://github.com/timmerjamshed

**Repository:** https://github.com/timmerjamshed/aws-cloud-cost-optimizer


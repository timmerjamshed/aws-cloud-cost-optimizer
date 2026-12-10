import csv
import json
from pathlib import Path
from html import escape


def generate_reports(inventory, findings):
    output_dir = Path("reports")
    output_dir.mkdir(exist_ok=True)

    # JSON findings
    json_file = output_dir / "findings.json"
    json_file.write_text(json.dumps(findings, indent=4))

    # CSV findings
    csv_file = output_dir / "findings.csv"

    fields = ["resource", "type", "severity", "finding", "evidence"]

    with csv_file.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(findings)

    # HTML dashboard
    rows = ""

    for item in findings:
        rows += f"""
        <tr>
            <td>{escape(str(item['resource']))}</td>
            <td>{escape(str(item['type']))}</td>
            <td>{escape(str(item['severity']))}</td>
            <td>{escape(str(item['finding']))}</td>
            <td>{escape(str(item['evidence']))}</td>
        </tr>
        """

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>AWS Cost Guard Report</title>
        <style>
            body {{ font-family: Arial; margin: 35px; background: #f4f6f8; }}
            h1 {{ color: #172b4d; }}
            .notice {{ background: #fff3cd; padding: 12px; }}
            .summary {{ background: white; padding: 20px; margin: 20px 0; }}
            table {{ width: 100%; border-collapse: collapse; background: white; }}
            th, td {{ padding: 12px; border: 1px solid #ddd; text-align: left; }}
            th {{ background: #172b4d; color: white; }}
        </style>
    </head>
    <body>
        <h1>AWS Cost Guard</h1>
        <div class="notice">
            DEMO REPORT — Generated from simulated sample inventory.
            This is not a live AWS account scan or actual savings estimate.
        </div>
        <div class="summary">
            <h2>Findings detected: {len(findings)}</h2>
            <p>Region: {escape(str(inventory.get('region', 'Unknown')))}</p>
            <p>Scan time: {escape(str(inventory.get('scan_time', 'Unknown')))}</p>
        </div>
        <table>
            <tr>
                <th>Resource</th>
                <th>Type</th>
                <th>Severity</th>
                <th>Finding</th>
                <th>Evidence</th>
            </tr>
            {rows}
        </table>
    </body>
    </html>
    """

    html_file = output_dir / "report.html"
    html_file.write_text(html)

    print("Reports generated:")
    print(json_file)
    print(csv_file)
    print(html_file)

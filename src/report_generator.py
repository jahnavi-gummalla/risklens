from datetime import datetime
import csv
import json
import os

from html_report_generator import generate_html_report
from executive_summary import generate_executive_summary


def calculate_summary(findings):
    summary = {
        "CRITICAL": 0,
        "HIGH": 0,
        "MEDIUM": 0,
        "LOW": 0
    }

    for finding in findings:
        risk = finding["risk"]
        if risk in summary:
            summary[risk] += 1

    return summary


def calculate_security_score(summary):
    score = 100

    score -= summary["CRITICAL"] * 20
    score -= summary["HIGH"] * 10
    score -= summary["MEDIUM"] * 5
    score -= summary["LOW"] * 2

    return max(score, 0)


def generate_json_report(findings, summary, security_score):
    report = {
        "project": "RiskLens",
        "scan_time": str(datetime.now()),
        "total_findings": len(findings),
        "security_score": security_score,
        "risk_summary": summary,
        "findings": findings
    }

    with open("reports/security_report.json", "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)


def generate_csv_report(findings):
    with open("reports/security_report.csv", "w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "service",
            "resource",
            "risk",
            "issue",
            "compliance",
            "recommendation"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(findings)


def generate_report(findings):
    os.makedirs("reports", exist_ok=True)

    summary = calculate_summary(findings)
    security_score = calculate_security_score(summary)

    generate_json_report(findings, summary, security_score)
    generate_csv_report(findings)
    generate_html_report(findings, summary, security_score)
    generate_executive_summary(findings, summary, security_score)

    print("Report generated: reports/security_report.json")
    print("Report generated: reports/security_report.csv")
    print("Report generated: reports/security_report.html")
    print("Report generated: reports/executive_summary.txt")

    print("\nExecutive Security Summary")
    print("-" * 30)
    print(f"Total Findings: {len(findings)}")
    print(f"Security Score: {security_score}/100")

    print("\nRisk Summary:")
    for risk, count in summary.items():
        print(f"- {risk}: {count}")
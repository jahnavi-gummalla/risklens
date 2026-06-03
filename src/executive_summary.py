def generate_executive_summary(findings, summary, security_score):
    with open("reports/executive_summary.txt", "w", encoding="utf-8") as file:
        file.write("RiskLens Executive Security Summary\n")
        file.write("=" * 40 + "\n\n")

        file.write(f"Security Score: {security_score}/100\n")
        file.write(f"Total Findings: {len(findings)}\n\n")

        file.write("Risk Breakdown\n")
        file.write("-" * 20 + "\n")

        for risk, count in summary.items():
            file.write(f"{risk}: {count}\n")

        file.write("\nTop Recommendations\n")
        file.write("-" * 20 + "\n")

        recommendations = []
        for finding in findings:
            recommendations.append(finding["recommendation"])

        for recommendation in sorted(set(recommendations)):
            file.write(f"- {recommendation}\n")
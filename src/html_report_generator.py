def generate_html_report(findings, summary, security_score):
    html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>RiskLens Security Report</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 40px;
            background-color: #f4f6f8;
            color: #222;
        }}
        .container {{
            background: white;
            padding: 30px;
            border-radius: 10px;
        }}
        h1 {{
            color: #1f2937;
        }}
        .score {{
            font-size: 28px;
            font-weight: bold;
            color: #b91c1c;
        }}
        .summary {{
            display: flex;
            gap: 20px;
            margin: 20px 0;
        }}
        .card {{
            background: #f9fafb;
            padding: 15px;
            border-radius: 8px;
            min-width: 120px;
            border: 1px solid #ddd;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }}
        th {{
            background-color: #1f2937;
            color: white;
        }}
        th, td {{
            padding: 10px;
            border: 1px solid #ddd;
            text-align: left;
        }}
        tr:nth-child(even) {{
            background-color: #f9fafb;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>RiskLens Security Report</h1>

        <h2>Executive Summary</h2>
        <p><strong>Total Findings:</strong> {len(findings)}</p>
        <p><strong>Security Score:</strong> <span class="score">{security_score}/100</span></p>

        <h2>Risk Summary</h2>
        <div class="summary">
            <div class="card"><strong>Critical</strong><br>{summary["CRITICAL"]}</div>
            <div class="card"><strong>High</strong><br>{summary["HIGH"]}</div>
            <div class="card"><strong>Medium</strong><br>{summary["MEDIUM"]}</div>
            <div class="card"><strong>Low</strong><br>{summary["LOW"]}</div>
        </div>

        <h2>Findings</h2>
        <table>
            <tr>
                <th>Service</th>
                <th>Resource</th>
                <th>Risk</th>
                <th>Issue</th>
                <th>Compliance</th>
                <th>Recommendation</th>
            </tr>
"""

    for finding in findings:
        html_content += f"""
            <tr>
                <td>{finding["service"]}</td>
                <td>{finding["resource"]}</td>
                <td>{finding["risk"]}</td>
                <td>{finding["issue"]}</td>
                <td>{finding["compliance"]}</td>
                <td>{finding["recommendation"]}</td>
            </tr>
"""

    html_content += """
        </table>
    </div>
</body>
</html>
"""

    with open("reports/security_report.html", "w", encoding="utf-8") as file:
        file.write(html_content)
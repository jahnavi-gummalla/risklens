def add_compliance_mapping(findings):
    compliance_map = {
        "EC2": "AWS Security Best Practices",
        "S3": "AWS Foundational Security Best Practices",
        "IAM": "CIS AWS Foundations Benchmark"
    }

    for finding in findings:
        service = finding["service"]
        finding["compliance"] = compliance_map.get(service, "General Cloud Security")

    return findings
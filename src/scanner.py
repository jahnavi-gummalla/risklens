from datetime import datetime

from report_generator import generate_report
from s3_scanner import scan_s3_buckets
from aws_iam_scanner import scan_real_iam_users
from ec2_scanner import scan_ec2
from security_group_scanner import scan_security_groups_real
from compliance_mapper import add_compliance_mapping


def main():
    print("RiskLens - Automated Cloud Vulnerability Assessment")
    print(f"Scan started at: {datetime.now()}")

    findings = []

    findings.extend(scan_s3_buckets())
    findings.extend(scan_security_groups_real())
    findings.extend(scan_real_iam_users())

    # Mock EC2 scanner is kept for demo coverage because the AWS account may not have EC2 instances.
    findings.extend(scan_ec2())

    findings = add_compliance_mapping(findings)

    generate_report(findings)

    print("\nFindings:")
    for finding in findings:
        print(f"- [{finding['risk']}] {finding['service']} | {finding['resource']}")
        print(f"  Issue: {finding['issue']}")
        print(f"  Compliance: {finding['compliance']}")
        print(f"  Recommendation: {finding['recommendation']}\n")


if __name__ == "__main__":
    main()
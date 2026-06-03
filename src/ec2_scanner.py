def scan_ec2():
    findings = [
        {
            "service": "EC2",
            "resource": "i-0123456789abcdef0",
            "risk": "HIGH",
            "issue": "Instance is associated with a publicly accessible security group",
            "recommendation": "Restrict inbound access to trusted networks."
        },
        {
            "service": "EC2",
            "resource": "i-0fedcba9876543210",
            "risk": "MEDIUM",
            "issue": "Detailed monitoring is disabled",
            "recommendation": "Enable CloudWatch detailed monitoring."
        },
        {
            "service": "EC2",
            "resource": "i-0abc123def456ghi7",
            "risk": "LOW",
            "issue": "Instance does not have recommended tags",
            "recommendation": "Apply environment, owner, and application tags."
        }
    ]

    return findings
def scan_iam():
    findings = [
        {
            "service": "IAM",
            "resource": "developer-admin-policy",
            "risk": "HIGH",
            "issue": "IAM policy contains wildcard permissions",
            "recommendation": "Replace wildcard permissions with least-privilege access."
        },
        {
            "service": "IAM",
            "resource": "legacy-user",
            "risk": "MEDIUM",
            "issue": "IAM user does not have MFA enabled",
            "recommendation": "Enable MFA for all IAM users."
        },
        {
            "service": "IAM",
            "resource": "unused-service-account",
            "risk": "LOW",
            "issue": "IAM credentials have not been rotated recently",
            "recommendation": "Rotate access keys regularly."
        }
    ]

    return findings
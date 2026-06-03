import boto3


def scan_real_iam_users():
    findings = []

    try:
        iam = boto3.client("iam")

        response = iam.list_users()

        for user in response["Users"]:
            findings.append(
                {
                    "service": "IAM",
                    "resource": user["UserName"],
                    "risk": "INFO",
                    "issue": "IAM user discovered",
                    "compliance": "AWS Inventory",
                    "recommendation": "Review user permissions and MFA status."
                }
            )

    except Exception as error:
        print(f"IAM Scan Error: {error}")

    return findings
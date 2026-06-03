import boto3


def scan_s3_buckets():
    findings = []

    try:
        s3 = boto3.client("s3")
        response = s3.list_buckets()

        for bucket in response["Buckets"]:
            bucket_name = bucket["Name"]

            findings.append({
                "service": "S3",
                "resource": bucket_name,
                "risk": "INFO",
                "issue": "S3 bucket discovered",
                "compliance": "AWS Inventory",
                "recommendation": "Review bucket security configuration."
            })

            try:
                encryption = s3.get_bucket_encryption(Bucket=bucket_name)
                rules = encryption.get("ServerSideEncryptionConfiguration", {}).get("Rules", [])

                if not rules:
                    findings.append({
                        "service": "S3",
                        "resource": bucket_name,
                        "risk": "MEDIUM",
                        "issue": "S3 bucket does not enforce default encryption",
                        "compliance": "AWS Foundational Security Best Practices",
                        "recommendation": "Enable default server-side encryption."
                    })

            except Exception:
                findings.append({
                    "service": "S3",
                    "resource": bucket_name,
                    "risk": "MEDIUM",
                    "issue": "S3 bucket encryption is not configured or could not be verified",
                    "compliance": "AWS Foundational Security Best Practices",
                    "recommendation": "Enable and verify default server-side encryption."
                })

            try:
                versioning = s3.get_bucket_versioning(Bucket=bucket_name)
                if versioning.get("Status") != "Enabled":
                    findings.append({
                        "service": "S3",
                        "resource": bucket_name,
                        "risk": "LOW",
                        "issue": "S3 bucket versioning is disabled",
                        "compliance": "AWS Foundational Security Best Practices",
                        "recommendation": "Enable bucket versioning for recovery protection."
                    })

            except Exception:
                findings.append({
                    "service": "S3",
                    "resource": bucket_name,
                    "risk": "LOW",
                    "issue": "S3 bucket versioning could not be verified",
                    "compliance": "AWS Foundational Security Best Practices",
                    "recommendation": "Review bucket versioning permissions and configuration."
                })

    except Exception as error:
        print(f"S3 Scan Error: {error}")

    return findings
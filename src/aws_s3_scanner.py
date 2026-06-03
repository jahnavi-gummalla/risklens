import boto3


def scan_real_s3_buckets():
    findings = []

    try:
        s3 = boto3.client("s3")

        response = s3.list_buckets()

        for bucket in response["Buckets"]:
            findings.append(
                {
                    "service": "S3",
                    "resource": bucket["Name"],
                    "risk": "INFO",
                    "issue": "Bucket discovered",
                    "compliance": "AWS Inventory",
                    "recommendation": "Review bucket security settings."
                }
            )

    except Exception as error:
        print(f"AWS Error: {error}")

    return findings
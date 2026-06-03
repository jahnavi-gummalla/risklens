import boto3


def scan_real_ec2_instances():
    findings = []

    try:
        ec2 = boto3.client("ec2")

        response = ec2.describe_instances()

        for reservation in response["Reservations"]:
            for instance in reservation["Instances"]:

                findings.append(
                    {
                        "service": "EC2",
                        "resource": instance["InstanceId"],
                        "risk": "INFO",
                        "issue": "EC2 instance discovered",
                        "compliance": "AWS Inventory",
                        "recommendation": "Review EC2 security configuration."
                    }
                )

    except Exception as error:
        print(f"EC2 Scan Error: {error}")

    return findings
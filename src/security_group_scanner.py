import boto3


def scan_security_groups_real():
    findings = []

    try:
        ec2 = boto3.client("ec2")

        response = ec2.describe_security_groups()

        for sg in response["SecurityGroups"]:

            group_id = sg["GroupId"]

            for permission in sg.get("IpPermissions", []):

                port = permission.get("FromPort")

                for ip_range in permission.get("IpRanges", []):

                    if ip_range.get("CidrIp") == "0.0.0.0/0":

                        findings.append(
                            {
                                "service": "EC2",
                                "resource": group_id,
                                "risk": "HIGH",
                                "issue": f"Port {port} exposed to the internet",
                                "compliance": "AWS Security Best Practices",
                                "recommendation": "Restrict public access to trusted IP ranges."
                            }
                        )

    except Exception as error:
        print(f"Security Group Scan Error: {error}")

    return findings
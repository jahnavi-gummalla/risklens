# 🔍 RiskLens

### Automated AWS Cloud Vulnerability Assessment & Reporting Platform

RiskLens is a Python-based cloud security assessment platform that discovers AWS resources, evaluates security posture, maps findings to security best practices, and generates executive-level reports.

The platform integrates with AWS using **boto3**, analyzes cloud resources, calculates a security score, and produces reports in multiple formats for security reviews and compliance assessments.

---

## Features

### AWS Resource Discovery

* Discover AWS S3 buckets
* Discover AWS IAM users
* Discover AWS Security Groups
* Discover AWS EC2 resources (when permissions are available)

### Security Assessment

* S3 bucket inventory analysis
* S3 versioning checks
* Security posture scoring
* Compliance mapping
* Security findings classification

### Compliance Mapping

Findings are mapped against:

* AWS Foundational Security Best Practices
* AWS Security Best Practices
* CIS AWS Foundations Benchmark

### Reporting Engine

RiskLens automatically generates:

* JSON reports
* CSV reports
* HTML dashboard reports
* Executive summary reports

---

## Architecture

```text
AWS Account
   |
   |-- S3 Buckets
   |-- IAM Users
   |-- EC2 Resources
   |-- Security Groups
   |
   v
RiskLens Scanner Engine
   |
   |-- S3 Scanner
   |-- IAM Scanner
   |-- EC2 Scanner
   |-- Security Group Scanner
   |
   v
Compliance Mapper
   |
   v
Security Scoring Engine
   |
   v
Report Generator
   |
   |-- JSON Report
   |-- CSV Report
   |-- HTML Dashboard
   |-- Executive Summary
```

---

## Project Structure

```text
RiskLens
│
├── docs
│   └── architecture.md
│
├── reports
│
├── screenshots
│
├── src
│   ├── aws_client.py
│   ├── aws_ec2_scanner.py
│   ├── aws_iam_scanner.py
│   ├── aws_s3_scanner.py
│   ├── compliance_mapper.py
│   ├── config.py
│   ├── ec2_scanner.py
│   ├── executive_summary.py
│   ├── html_report_generator.py
│   ├── iam_scanner.py
│   ├── report_generator.py
│   ├── s3_scanner.py
│   ├── scanner.py
│   └── security_group_scanner.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd risklens
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the scanner:

```bash
python src/scanner.py
```

---

## Generated Reports

Reports are automatically generated inside the `reports/` directory.

```text
reports/
├── security_report.json
├── security_report.csv
├── security_report.html
└── executive_summary.txt
```

---

## Sample Security Capabilities

### S3 Security Analysis

* Bucket discovery
* Versioning assessment
* Security configuration review

### IAM Assessment

* IAM user discovery
* Security review recommendations

### Security Group Assessment

* Public exposure detection
* Risk identification
* Security recommendations

---

## Security Score

RiskLens calculates a security posture score based on identified findings and severity levels.

Example:

```text
Security Score: 69/100
```

---

## Technologies Used

* Python
* AWS
* boto3
* JSON
* CSV
* HTML
* IAM
* S3
* EC2

---

## Future Enhancements

* Automated remediation recommendations
* Multi-region scanning
* CloudWatch integration
* Security Hub integration
* PDF reporting
* Scheduled security assessments

---

## Author

Built as a cloud security portfolio project focused on AWS security assessment, reporting, and automation.

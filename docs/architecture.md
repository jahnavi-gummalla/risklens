# RiskLens Architecture

## Overview

RiskLens is an automated AWS cloud vulnerability assessment and reporting platform built with Python and boto3.

It scans AWS resources, identifies cloud security risks, maps findings to compliance/security best practices, calculates a security posture score, and generates multiple report formats.

## Architecture Flow

```text
AWS Account
   |
   |-- S3 Buckets
   |-- IAM Users
   |-- EC2 / Security Groups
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
Risk Scoring Engine
   |
   v
Report Generator
   |
   |-- JSON Report
   |-- CSV Report
   |-- HTML Dashboard
   |-- Executive Summary
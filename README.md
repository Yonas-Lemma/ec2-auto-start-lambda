# EC2 Auto Start Lambda

## Overview

This AWS Lambda function automatically starts all stopped EC2 instances in your AWS account. It helps ensure that critical instances are running without manual intervention, improving operational efficiency and reducing downtime.

---

## Architecture

<img width="1208" height="763" alt="image" src="https://github.com/user-attachments/assets/9f7d8259-296d-4bca-834f-e9940911c353" />


---

## Features

- Scans all EC2 instances in the account.
- Starts instances that are in the `stopped` state.
- Logs success and error messages for each instance.
- Lightweight Python implementation using Boto3.

---

## How It Works

1. The Lambda function is triggered (commonly via a scheduled EventBridge rule).
2. It uses the Boto3 EC2 resource interface to list all instances.
3. For each instance in the `stopped` state, it calls the `start()` method.
4. Logs the outcome for monitoring and troubleshooting.

---

## Prerequisites

- AWS account with permissions to create and run Lambda functions.
- Lambda execution role with the following permissions:
  - `ec2:DescribeInstances`
  - `ec2:StartInstances`
  - `logs:CreateLogGroup`
  - `logs:CreateLogStream`
  - `logs:PutLogEvents`

---

## Deployment Steps

1. Create an IAM 

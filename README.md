# 🌍 Multi-Region NoSQL Database ETL System

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![AWS](https://img.shields.io/badge/AWS-Serverless-orange.svg)](https://aws.amazon.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A robust, cloud-native Data Engineering solution designed to parse, transform, and migrate JSON data from AWS S3 directly into Amazon DynamoDB. 

This project utilizes **DynamoDB Global Tables** spanning across `ap-south-1` (Mumbai) and `us-east-1` (N. Virginia) to ensure **<100ms read/write latency worldwide**, delivering a highly available and resilient multi-region architecture.

## 🌟 Architecture & Workflow
1. **Data Ingestion**: Raw JSON data files are uploaded to an Amazon S3 bucket.
2. **Event Trigger**: S3 `ObjectCreated` event automatically triggers the ETL pipeline.
3. **ETL Execution (AWS Lambda)**: A Python script extracts the JSON file, parses/transforms the data (mapping floats to Decimals for DynamoDB compatibility), and prepares it for ingestion.
4. **Data Loading**: Using boto3 `batch_writer`, data is securely and efficiently loaded into the primary Amazon DynamoDB table.
5. **Global Replication**: DynamoDB Global Tables automatically replicate the data asynchronously between `ap-south-1` and `us-east-1` to provide single-digit millisecond latency to a global user base.

## 🛠️ Technology Stack
- **Language**: Python (boto3)
- **Database**: Amazon DynamoDB (Global Tables)
- **Storage**: Amazon S3
- **Compute**: AWS Lambda
- **Security**: AWS IAM (Least Privilege Access)

## 📋 Key Achievements
- Engineered an automated serverless ETL pipeline utilizing AWS S3, Lambda, and Python.
- Leveraged DynamoDB Global Tables to active-active multi-region replication.
- Achieved **<100ms global latency** for read/write operations spanning AP and US regions.
- Designed secure IAM roles to restrict S3 read operations and DynamoDB write permissions securely.

## 🚀 Setup & Deployment Guide

### 1. Create DynamoDB Global Table
1. Go to AWS Management Console -> **DynamoDB**.
2. Create a Table (e.g., `GlobalUsersTable`) with your desired Partition Key (e.g., `user_id`) in `ap-south-1`.
3. Go to the **Global Tables** tab for your new table.
4. Add the `us-east-1` region to create the replica. DynamoDB will automatically manage the replication.

### 2. Configure the S3 Bucket
1. Create an **S3 Bucket** (e.g., `my-etl-landing-bucket-ap-south-1`).
2. Go to bucket properties and configure an **Event Notification**.
3. Set the event type to `All object create events` and set the target to the AWS Lambda function (created in Step 3).

### 3. Deploy the ETL Lambda Function
1. Create a Python 3.9+ Lambda function.
2. Add the code from `src/etl_s3_to_dynamodb.py`.
3. Create an **IAM Role** for the Lambda function containing:
   - `s3:GetObject` on your landing S3 bucket.
   - `dynamodb:BatchWriteItem` and `dynamodb:PutItem` on your DynamoDB table.
   - `logs:CreateLogStream` and `logs:PutLogEvents` for CloudWatch logging.

### 4. Test the Pipeline
1. Upload a valid JSON array file to your S3 bucket.
   ```json
   [
     {"user_id": "101", "name": "Alice", "status": "active"},
     {"user_id": "102", "name": "Bob", "status": "inactive"}
   ]
   ```
2. Verify the items populate in the DynamoDB table in `ap-south-1`.
3. Switch regions to `us-east-1` and verify the data has replicated seamlessly!

## 📂 Project Structure
```text
.
├── src/
│   └── etl_s3_to_dynamodb.py    # Python ETL script
├── requirements.txt             # Python dependencies (boto3)
└── README.md                    # Project documentation
```

## 👨‍💻 Author

**Vaibhav Sudrik**
- **Email**: [vaibhavsudrik2005@gmail.com](mailto:vaibhavsudrik2005@gmail.com)
- **GitHub**: [@vaibhav343343](https://github.com/vaibhav343343)

## 📄 License
This project is licensed under the [MIT License](LICENSE).

# AWS Serverless Student Management System

A cloud-based Student Registration and Management System built using AWS services. The application allows students to register through a web form, processes registration requests using AWS Lambda, and stores student information in Amazon DynamoDB.

## Project Overview

This project demonstrates how to build and deploy a serverless application using Amazon Web Services (AWS). It uses AWS managed services to handle student registration without managing traditional servers.

## AWS Architecture

Student Registration Webpage
        ↓
Amazon API Gateway
        ↓
AWS Lambda (Python)
        ↓
Amazon DynamoDB
        ↓
Student Records Stored

## AWS Services Used

- **Amazon API Gateway:** Receives HTTP requests and connects the webpage to the backend.
- **AWS Lambda:** Executes Python code to process student registration requests.
- **Amazon DynamoDB:** Stores student registration details.
- **AWS IAM:** Manages permissions and secure access between AWS services.
- **Amazon CloudWatch:** Provides Lambda logs and monitoring.

## Project Features

- Student registration through a web form.
- Serverless backend processing using AWS Lambda.
- API request handling using Amazon API Gateway.
- Automatic unique student ID generation.
- Student information storage in Amazon DynamoDB.
- Registration success response.

## Application Workflow

1. Student opens the registration webpage.
2. API Gateway receives the registration request.
3. AWS Lambda executes the Python function.
4. Lambda processes the submitted student information.
5. Student details are stored in Amazon DynamoDB.
6. The application displays a registration success message.

## Project Screenshots

Add your AWS architecture diagram and application screenshots here.

## Future Enhancements

- Retrieve all student records from DynamoDB.
- Search students using their unique student ID.
- Update student information.
- Delete student records.
- Send registration emails using Amazon SES.
- Improve monitoring using Amazon CloudWatch.

## Learning Outcomes

- Understanding AWS serverless architecture.
- Working with API Gateway and Lambda integration.
- Learning DynamoDB data storage.
- Understanding IAM roles and permissions.
- Deploying and managing cloud-based applications.

## Project Information

**Project Name:** AWS Serverless Student Management System

**Cloud Platform:** Amazon Web Services (AWS)

**Region:** Asia Pacific (Mumbai) – ap-south-1

**Backend Runtime:** Python 3.12

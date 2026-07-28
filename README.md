# Assignment 1 – Automated S3 Bucket Cleanup

## Objective

Automatically delete objects older than 30 days from an Amazon S3 bucket using AWS Lambda and Boto3.

## AWS Services Used

- Amazon S3
- AWS Lambda
- IAM
- CloudWatch Logs

## Steps Performed

1. Created an S3 bucket.
2. Uploaded sample files.
3. Created an IAM Role with least-privilege permissions.
4. Developed a Lambda function using Python 3.14 and Boto3.
5. Used an S3 paginator to list all objects.
6. Compared each object's LastModified timestamp with the current UTC time.
7. Deleted objects older than 5 Minutes.
9. Tested the function manually.

## IAM Permissions

- s3:ListBucket
- s3:DeleteObject

## Testing

For testing, the threshold was temporarily reduced to 5 minutes. After validation, it was restored to 30 days.

## Discussion

Amazon S3 Lifecycle Rules are the preferred solution for simple age-based deletion because they are fully managed and require no code. Lambda is a better choice when deletion depends on custom conditions such as file naming patterns, metadata, or when additional actions (for example, sending notifications or updating another AWS service) are required.

## Cleanup

- Deleted the Lambda function (optional)
- Removed the test bucket
- Deleted uploaded test files
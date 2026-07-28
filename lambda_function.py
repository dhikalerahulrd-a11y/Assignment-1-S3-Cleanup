import boto3
from datetime import datetime, timezone, timedelta

# -----------------------------
# Configuration
# -----------------------------
BUCKET_NAME = "rahul-s3-cleanup-demo"

# Final Submission
# AGE_IN_DAYS = 30

# For Testing
AGE_IN_MINUTES = 5

s3 = boto3.client("s3")


def lambda_handler(event, context):

    paginator = s3.get_paginator("list_objects_v2")

    now = datetime.now(timezone.utc)

    deleted_files = []

    for page in paginator.paginate(Bucket=BUCKET_NAME):

        if "Contents" not in page:
            continue

        for obj in page["Contents"]:

            key = obj["Key"]

            last_modified = obj["LastModified"]

            age = now - last_modified

            if age > timedelta(minutes=AGE_IN_MINUTES):

                s3.delete_object(
                    Bucket=BUCKET_NAME,
                    Key=key
                )

                print(f"Deleted : {key}")

                deleted_files.append(key)

    if deleted_files:

        print("\nDeleted Objects:")

        for file in deleted_files:
            print(file)

    else:
        print("No old files found.")

    return {
        "statusCode": 200,
        "deleted": deleted_files
    }
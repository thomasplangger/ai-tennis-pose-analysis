import os

# Read credentials from environment variables.
# Keep this file free of hardcoded secrets.
access_key = os.getenv("AWS_ACCESS_KEY_ID", "")
secret_access_key = os.getenv("AWS_SECRET_ACCESS_KEY", "")
bucket_name = os.getenv("S3_BUCKET_NAME", "")

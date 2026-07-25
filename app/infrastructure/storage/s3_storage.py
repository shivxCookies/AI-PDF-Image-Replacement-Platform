"""
S3Storage -- StorageInterface implementation backed by AWS S3, used when
Settings.STORAGE_BACKEND == "s3" (production).
"""

# TODO: implement class S3Storage(StorageInterface) using boto3/aioboto3,
# generating pre-signed URLs for get_signed_url().

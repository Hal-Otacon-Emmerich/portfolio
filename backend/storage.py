import boto3

from botocore.config import Config

from config import settings

s3 = boto3.client(
    "s3",
    endpoint_url=settings.s3_endpoint,
    region_name=settings.s3_region,
    aws_access_key_id=settings.s3_access_key,
    aws_secret_access_key=settings.s3_secret_key,
    config=Config(
        s3={"addressing_style": "path"},
        request_checksum_calculation="when_required",
    ),
)

def upload_pdf(key: str, data: bytes) -> str:
    s3.put_object(
        Bucket=settings.s3_bucket,
        Key=key,
        Body=data,
        ContentType="application/pdf",
        ContentDisposition=f'attachment; filename="{key}"',
        CacheControl="no-cache",
    )
    return f"{settings.s3_endpoint}/{settings.s3_bucket}/{key}"
"""
AWS S3 utilities for video storage
"""
import boto3
from botocore.exceptions import ClientError
from typing import Optional
import os
from app.core.config import get_settings

settings = get_settings()


class S3Client:
    """S3 client wrapper for video storage operations"""

    def __init__(self):
        self.s3 = boto3.client(
            's3',
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            region_name=settings.AWS_REGION
        )
        self.bucket_name = settings.S3_BUCKET_NAME

    def upload_file(self, file_path: str, object_name: Optional[str] = None) -> str:
        """
        Upload a file to S3

        Args:
            file_path: Local file path
            object_name: S3 object name (defaults to basename of file_path)

        Returns:
            Public URL of the uploaded file
        """
        if object_name is None:
            object_name = os.path.basename(file_path)

        try:
            self.s3.upload_file(
                file_path,
                self.bucket_name,
                object_name,
                ExtraArgs={'ACL': 'public-read', 'ContentType': 'video/mp4'}
            )

            # Generate public URL
            url = f"https://{self.bucket_name}.s3.{settings.AWS_REGION}.amazonaws.com/{object_name}"
            return url

        except ClientError as e:
            raise Exception(f"Failed to upload to S3: {str(e)}")

    def delete_file(self, object_name: str) -> bool:
        """
        Delete a file from S3

        Args:
            object_name: S3 object name

        Returns:
            True if successful
        """
        try:
            self.s3.delete_object(Bucket=self.bucket_name, Key=object_name)
            return True
        except ClientError as e:
            raise Exception(f"Failed to delete from S3: {str(e)}")

    def generate_presigned_url(self, object_name: str, expiration: int = 3600) -> str:
        """
        Generate a presigned URL for temporary access

        Args:
            object_name: S3 object name
            expiration: URL expiration time in seconds (default: 1 hour)

        Returns:
            Presigned URL
        """
        try:
            url = self.s3.generate_presigned_url(
                'get_object',
                Params={'Bucket': self.bucket_name, 'Key': object_name},
                ExpiresIn=expiration
            )
            return url
        except ClientError as e:
            raise Exception(f"Failed to generate presigned URL: {str(e)}")


def upload_to_s3(file_path: str, object_name: Optional[str] = None) -> str:
    """
    Convenience function to upload a file to S3

    Args:
        file_path: Local file path
        object_name: S3 object name (optional)

    Returns:
        Public URL of the uploaded file
    """
    # For mock mode, return a mock URL
    if settings.VIDEO_GEN_PROVIDER == "mock":
        return f"https://mock-cdn.genfeed.app/videos/{os.path.basename(file_path)}"

    client = S3Client()
    return client.upload_file(file_path, object_name)

# s3_data_engineer.py
# This script demonstrates common AWS S3 operations for a data engineer using boto3.
# S3 (Simple Storage Service) is used for storing and retrieving large amounts of data.
# Prerequisites: Install boto3 via pip (pip install boto3), and configure AWS credentials (aws configure).

import boto3  # Import boto3 library to interact with AWS services

# Create an S3 client
# This client allows us to perform operations on S3 buckets and objects.
s3_client = boto3.client('s3')  # 's3' specifies the service; client provides low-level access

# Function to list all S3 buckets
def list_buckets():
    """
    Lists all S3 buckets in the AWS account.
    This is useful for data engineers to see available storage locations.
    """
    try:
        response = s3_client.list_buckets()  # Call the list_buckets API
        print("Buckets:")
        for bucket in response['Buckets']:
            print(f"  - {bucket['Name']}")  # Print bucket names
    except Exception as e:
        print(f"Error listing buckets: {e}")  # Handle errors, e.g., permissions

# Function to create a new S3 bucket
def create_bucket(bucket_name, region='us-east-1'):
    """
    Creates a new S3 bucket.
    Parameters:
    - bucket_name: Unique name for the bucket.
    - region: AWS region where the bucket will be created (default: us-east-1).
    Data engineers use this to set up storage for datasets.
    """
    try:
        if region == 'us-east-1':
            s3_client.create_bucket(Bucket=bucket_name)  # For us-east-1, no LocationConstraint needed
        else:
            s3_client.create_bucket(
                Bucket=bucket_name,
                CreateBucketConfiguration={'LocationConstraint': region}  # Specify region for others
            )
        print(f"Bucket '{bucket_name}' created successfully.")
    except Exception as e:
        print(f"Error creating bucket: {e}")

# Function to upload a file to S3
def upload_file(file_path, bucket_name, key):
    """
    Uploads a local file to an S3 bucket.
    Parameters:
    - file_path: Path to the local file.
    - bucket_name: Target S3 bucket.
    - key: Key (path) in the bucket for the object.
    Useful for ingesting data into S3.
    """
    try:
        s3_client.upload_file(file_path, bucket_name, key)  # Upload the file
        print(f"File '{file_path}' uploaded to '{bucket_name}/{key}'.")
    except Exception as e:
        print(f"Error uploading file: {e}")

# Function to download a file from S3
def download_file(bucket_name, key, download_path):
    """
    Downloads an object from S3 to a local path.
    Parameters:
    - bucket_name: Source S3 bucket.
    - key: Key of the object in the bucket.
    - download_path: Local path to save the file.
    Useful for retrieving data for processing.
    """
    try:
        s3_client.download_file(bucket_name, key, download_path)  # Download the object
        print(f"File downloaded from '{bucket_name}/{key}' to '{download_path}'.")
    except Exception as e:
        print(f"Error downloading file: {e}")

# Function to list objects in a bucket
def list_objects(bucket_name, prefix=''):
    """
    Lists objects in an S3 bucket, optionally with a prefix.
    Parameters:
    - bucket_name: S3 bucket name.
    - prefix: Optional prefix to filter objects (e.g., folder path).
    Helps in exploring bucket contents.
    """
    try:
        response = s3_client.list_objects_v2(Bucket=bucket_name, Prefix=prefix)  # List objects
        if 'Contents' in response:
            print(f"Objects in '{bucket_name}' with prefix '{prefix}':")
            for obj in response['Contents']:
                print(f"  - {obj['Key']} (Size: {obj['Size']} bytes)")
        else:
            print(f"No objects found in '{bucket_name}' with prefix '{prefix}'.")
    except Exception as e:
        print(f"Error listing objects: {e}")

# Function to delete an object from S3
def delete_object(bucket_name, key):
    """
    Deletes an object from an S3 bucket.
    Parameters:
    - bucket_name: S3 bucket name.
    - key: Key of the object to delete.
    Used for cleaning up data.
    """
    try:
        s3_client.delete_object(Bucket=bucket_name, Key=key)  # Delete the object
        print(f"Object '{key}' deleted from '{bucket_name}'.")
    except Exception as e:
        print(f"Error deleting object: {e}")

# Example usage (uncomment to run)
# list_buckets()
# create_bucket('my-data-bucket', 'us-west-2')
# upload_file('data.csv', 'my-data-bucket', 'input/data.csv')
# download_file('my-data-bucket', 'input/data.csv', 'downloaded_data.csv')
# list_objects('my-data-bucket', 'input/')
# delete_object('my-data-bucket', 'input/data.csv')

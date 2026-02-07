# kinesis_data_engineer.py
# This script demonstrates common AWS Kinesis operations for a data engineer using boto3.
# Kinesis is a platform for streaming data on AWS, used for real-time data ingestion and processing.
# Prerequisites: Install boto3 via pip (pip install boto3), and configure AWS credentials (aws configure).

import boto3  # Import boto3 library to interact with AWS services
import json  # For handling JSON data in records

# Create Kinesis clients
# 'kinesis' client for stream management, 'kinesisanalytics' for analytics if needed, but focusing on core here.
kinesis_client = boto3.client('kinesis')  # 'kinesis' specifies the service; client provides low-level access

# Function to list Kinesis streams
def list_streams():
    """
    Lists all Kinesis streams in the account.
    Useful for data engineers to see available data streams for ingestion.
    """
    try:
        response = kinesis_client.list_streams()
        print("Kinesis Streams:")
        for stream_name in response['StreamNames']:
            print(f"  - {stream_name}")
    except Exception as e:
        print(f"Error listing streams: {e}")

# Function to create a Kinesis stream
def create_stream(stream_name, shard_count):
    """
    Creates a new Kinesis stream.
    Parameters:
    - stream_name: Name of the stream.
    - shard_count: Number of shards (affects throughput; each shard ~1MB/s ingest, 2MB/s egress).
    Streams are used to collect and transport large volumes of data in real-time.
    """
    try:
        kinesis_client.create_stream(StreamName=stream_name, ShardCount=shard_count)
        print(f"Stream '{stream_name}' created with {shard_count} shards.")
    except Exception as e:
        print(f"Error creating stream: {e}")

# Function to describe a Kinesis stream
def describe_stream(stream_name):
    """
    Retrieves detailed information about a Kinesis stream.
    Parameters:
    - stream_name: Name of the stream.
    Useful for checking stream status, shard details, etc.
    """
    try:
        response = kinesis_client.describe_stream(StreamName=stream_name)
        stream = response['StreamDescription']
        print(f"Stream '{stream_name}': Status {stream['StreamStatus']}, Shards: {len(stream['Shards'])}")
    except Exception as e:
        print(f"Error describing stream: {e}")

# Function to put a record into a Kinesis stream
def put_record(stream_name, data, partition_key):
    """
    Puts a single record into a Kinesis stream.
    Parameters:
    - stream_name: Name of the stream.
    - data: The data to send (string or bytes).
    - partition_key: Key for partitioning records across shards.
    Records are the basic unit of data in Kinesis streams.
    """
    try:
        response = kinesis_client.put_record(
            StreamName=stream_name,
            Data=json.dumps(data) if isinstance(data, dict) else data,  # Convert dict to JSON string
            PartitionKey=partition_key
        )
        print(f"Record put into stream '{stream_name}' with sequence number: {response['SequenceNumber']}")
    except Exception as e:
        print(f"Error putting record: {e}")

# Function to get records from a Kinesis stream (using shard iterator)
def get_records(stream_name, shard_id):
    """
    Retrieves records from a specific shard in a Kinesis stream.
    Parameters:
    - stream_name: Name of the stream.
    - shard_id: ID of the shard to read from.
    This is for consuming data; in production, use Kinesis Consumer Library or Firehose.
    """
    try:
        # Get shard iterator
        iterator_response = kinesis_client.get_shard_iterator(
            StreamName=stream_name,
            ShardId=shard_id,
            ShardIteratorType='TRIM_HORIZON'  # Start from the beginning
        )
        shard_iterator = iterator_response['ShardIterator']

        # Get records
        records_response = kinesis_client.get_records(ShardIterator=shard_iterator)
        print(f"Retrieved {len(records_response['Records'])} records from shard '{shard_id}':")
        for record in records_response['Records']:
            data = json.loads(record['Data']) if record['Data'] else None
            print(f"  - Sequence: {record['SequenceNumber']}, Data: {data}")
    except Exception as e:
        print(f"Error getting records: {e}")

# Function to delete a Kinesis stream
def delete_stream(stream_name):
    """
    Deletes a Kinesis stream.
    Parameters:
    - stream_name: Name of the stream to delete.
    Used for cleanup when the stream is no longer needed.
    """
    try:
        kinesis_client.delete_stream(StreamName=stream_name, EnforceConsumerDeletion=True)
        print(f"Stream '{stream_name}' deletion initiated.")
    except Exception as e:
        print(f"Error deleting stream: {e}")

# Example usage (uncomment to run; replace with actual values)
# list_streams()
# create_stream('my-kinesis-stream', 1)
# describe_stream('my-kinesis-stream')
# put_record('my-kinesis-stream', {'message': 'Hello Kinesis'}, 'partition-1')
# get_records('my-kinesis-stream', 'shardId-000000000000')  # Replace with actual shard ID
# delete_stream('my-kinesis-stream')

# dynamodb_data_engineer.py
# This script demonstrates common AWS DynamoDB operations for a data engineer using boto3.
# DynamoDB is a NoSQL database service for high-performance, scalable applications.
# Prerequisites: Install boto3 via pip (pip install boto3), and configure AWS credentials (aws configure).

import boto3  # Import boto3 library to interact with AWS services

# Create a DynamoDB client and resource
# Client provides low-level access, resource provides higher-level object-oriented interface.
dynamodb_client = boto3.client('dynamodb')  # 'dynamodb' specifies the service
dynamodb_resource = boto3.resource('dynamodb')  # Resource for easier table operations

# Function to list DynamoDB tables
def list_tables():
    """
    Lists all DynamoDB tables in the account.
    Useful for data engineers to see available NoSQL tables for data storage.
    """
    try:
        response = dynamodb_client.list_tables()
        print("DynamoDB Tables:")
        for table_name in response['TableNames']:
            print(f"  - {table_name}")
    except Exception as e:
        print(f"Error listing tables: {e}")

# Function to create a DynamoDB table
def create_table(table_name, key_schema, attribute_definitions, billing_mode='PAY_PER_REQUEST'):
    """
    Creates a new DynamoDB table.
    Parameters:
    - table_name: Name of the table.
    - key_schema: List of key attributes (e.g., [{'AttributeName': 'id', 'KeyType': 'HASH'}]).
    - attribute_definitions: List of attribute definitions (e.g., [{'AttributeName': 'id', 'AttributeType': 'S'}]).
    - billing_mode: 'PAY_PER_REQUEST' or 'PROVISIONED'.
    Tables store items with primary keys for fast access.
    """
    try:
        dynamodb_client.create_table(
            TableName=table_name,
            KeySchema=key_schema,
            AttributeDefinitions=attribute_definitions,
            BillingMode=billing_mode
        )
        print(f"Table '{table_name}' creation initiated.")
    except Exception as e:
        print(f"Error creating table: {e}")

# Function to put an item into a DynamoDB table
def put_item(table_name, item):
    """
    Inserts or updates an item in a DynamoDB table.
    Parameters:
    - table_name: Name of the table.
    - item: Dict of item attributes (e.g., {'id': '123', 'name': 'John'}).
    Items are records in NoSQL; no schema required beyond keys.
    """
    try:
        table = dynamodb_resource.Table(table_name)
        table.put_item(Item=item)
        print(f"Item put into table '{table_name}'.")
    except Exception as e:
        print(f"Error putting item: {e}")

# Function to get an item from a DynamoDB table
def get_item(table_name, key):
    """
    Retrieves an item from a DynamoDB table by its primary key.
    Parameters:
    - table_name: Name of the table.
    - key: Dict of key attributes (e.g., {'id': '123'}).
    Fast lookups using partition/sort keys.
    """
    try:
        table = dynamodb_resource.Table(table_name)
        response = table.get_item(Key=key)
        if 'Item' in response:
            print(f"Item retrieved: {response['Item']}")
        else:
            print("Item not found.")
    except Exception as e:
        print(f"Error getting item: {e}")

# Function to scan a DynamoDB table
def scan_table(table_name):
    """
    Scans all items in a DynamoDB table (not recommended for large tables; use query instead).
    Parameters:
    - table_name: Name of the table.
    Scans return all items; expensive for large datasets.
    """
    try:
        table = dynamodb_resource.Table(table_name)
        response = table.scan()
        print(f"Scanned {response['Count']} items from table '{table_name}':")
        for item in response['Items']:
            print(f"  - {item}")
    except Exception as e:
        print(f"Error scanning table: {e}")

# Function to delete an item from a DynamoDB table
def delete_item(table_name, key):
    """
    Deletes an item from a DynamoDB table by its primary key.
    Parameters:
    - table_name: Name of the table.
    - key: Dict of key attributes.
    Used for removing data.
    """
    try:
        table = dynamodb_resource.Table(table_name)
        table.delete_item(Key=key)
        print(f"Item deleted from table '{table_name}'.")
    except Exception as e:
        print(f"Error deleting item: {e}")

# Function to delete a DynamoDB table
def delete_table(table_name):
    """
    Deletes a DynamoDB table.
    Parameters:
    - table_name: Name of the table to delete.
    Used for cleanup.
    """
    try:
        dynamodb_client.delete_table(TableName=table_name)
        print(f"Table '{table_name}' deletion initiated.")
    except Exception as e:
        print(f"Error deleting table: {e}")

# Example usage (uncomment to run; replace with actual values)
# list_tables()
# create_table('my-dynamodb-table', [{'AttributeName': 'id', 'KeyType': 'HASH'}], [{'AttributeName': 'id', 'AttributeType': 'S'}])
# put_item('my-dynamodb-table', {'id': '1', 'name': 'Alice', 'age': 30})
# get_item('my-dynamodb-table', {'id': '1'})
# scan_table('my-dynamodb-table')
# delete_item('my-dynamodb-table', {'id': '1'})
# delete_table('my-dynamodb-table')

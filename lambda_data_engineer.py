# lambda_data_engineer.py
# This script demonstrates common AWS Lambda operations for a data engineer using boto3.
# Lambda is a serverless compute service that runs code in response to events, useful for ETL, data processing, etc.
# Prerequisites: Install boto3 via pip (pip install boto3), and configure AWS credentials (aws configure).

import boto3  # Import boto3 library to interact with AWS services
import zipfile  # For creating deployment packages
import io  # For in-memory file operations

# Create a Lambda client
# This client allows us to perform operations on Lambda functions, such as creating, invoking, and managing them.
lambda_client = boto3.client('lambda')  # 'lambda' specifies the service; client provides low-level access

# Function to list Lambda functions
def list_functions():
    """
    Lists all Lambda functions in the account.
    Useful for data engineers to see available serverless functions for data processing.
    """
    try:
        response = lambda_client.list_functions()
        print("Lambda Functions:")
        for function in response['Functions']:
            print(f"  - {function['FunctionName']}: Runtime {function['Runtime']}, Status {function.get('State', 'Active')}")
    except Exception as e:
        print(f"Error listing functions: {e}")

# Function to create a Lambda function
def create_function(function_name, runtime, role_arn, handler, code_string, description=''):
    """
    Creates a new Lambda function.
    Parameters:
    - function_name: Name of the function.
    - runtime: Runtime environment (e.g., 'python3.8').
    - role_arn: IAM role ARN for the function.
    - handler: Handler function (e.g., 'lambda_function.lambda_handler').
    - code_string: Python code as a string for the function.
    - description: Optional description.
    Lambda functions execute code without managing servers.
    """
    try:
        # Create a ZIP file in memory with the code
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, 'w') as zip_file:
            zip_file.writestr('lambda_function.py', code_string)
        zip_buffer.seek(0)

        lambda_client.create_function(
            FunctionName=function_name,
            Runtime=runtime,
            Role=role_arn,
            Handler=handler,
            Code={'ZipFile': zip_buffer.read()},
            Description=description
        )
        print(f"Function '{function_name}' created successfully.")
    except Exception as e:
        print(f"Error creating function: {e}")

# Function to invoke a Lambda function
def invoke_function(function_name, payload=None):
    """
    Invokes a Lambda function synchronously.
    Parameters:
    - function_name: Name of the function to invoke.
    - payload: Optional JSON payload as a dict.
    Returns the response from the function.
    Useful for testing or triggering data processing.
    """
    try:
        response = lambda_client.invoke(
            FunctionName=function_name,
            Payload=json.dumps(payload) if payload else '{}'
        )
        print(f"Function '{function_name}' invoked. Status: {response['StatusCode']}")
        if 'Payload' in response:
            result = json.loads(response['Payload'].read())
            print(f"Response: {result}")
    except Exception as e:
        print(f"Error invoking function: {e}")

# Function to update a Lambda function's code
def update_function_code(function_name, code_string):
    """
    Updates the code of an existing Lambda function.
    Parameters:
    - function_name: Name of the function.
    - code_string: New Python code as a string.
    Allows deploying new versions of data processing logic.
    """
    try:
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, 'w') as zip_file:
            zip_file.writestr('lambda_function.py', code_string)
        zip_buffer.seek(0)

        lambda_client.update_function_code(
            FunctionName=function_name,
            ZipFile=zip_buffer.read()
        )
        print(f"Function '{function_name}' code updated.")
    except Exception as e:
        print(f"Error updating function code: {e}")

# Function to delete a Lambda function
def delete_function(function_name):
    """
    Deletes a Lambda function.
    Parameters:
    - function_name: Name of the function to delete.
    Used for cleanup of unused functions.
    """
    try:
        lambda_client.delete_function(FunctionName=function_name)
        print(f"Function '{function_name}' deleted.")
    except Exception as e:
        print(f"Error deleting function: {e}")

# Example usage (uncomment to run; replace with actual values)
# list_functions()
# code = """
# import json
# def lambda_handler(event, context):
#     return {'statusCode': 200, 'body': json.dumps('Hello from Lambda!')}
# """
# create_function('my-lambda-function', 'python3.8', 'arn:aws:iam::123456789012:role/LambdaRole', 'lambda_function.lambda_handler', code, 'Sample function')
# invoke_function('my-lambda-function', {'key': 'value'})
# update_function_code('my-lambda-function', code.replace('Hello', 'Updated Hello'))
# delete_function('my-lambda-function')

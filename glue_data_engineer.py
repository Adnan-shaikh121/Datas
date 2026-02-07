# glue_data_engineer.py
# This script demonstrates common AWS Glue operations for a data engineer using boto3.
# Glue is a managed ETL service for data discovery, cataloging, and job execution.
# Prerequisites: Install boto3 via pip (pip install boto3), and configure AWS credentials (aws configure).

import boto3  # Import boto3 library to interact with AWS services

# Create a Glue client
# This client allows us to perform operations on Glue resources like databases, tables, crawlers, and jobs.
glue_client = boto3.client('glue')  # 'glue' specifies the service; client provides low-level access

# Function to list Glue databases
def list_databases():
    """
    Lists all Glue databases in the catalog.
    Databases in Glue are logical containers for tables, useful for organizing data schemas.
    """
    try:
        response = glue_client.get_databases()  # Call the get_databases API
        print("Glue Databases:")
        for db in response['DatabaseList']:
            print(f"  - {db['Name']}: {db.get('Description', 'No description')}")
    except Exception as e:
        print(f"Error listing databases: {e}")  # Handle errors, e.g., permissions

# Function to create a Glue database
def create_database(database_name, description=''):
    """
    Creates a new Glue database.
    Parameters:
    - database_name: Name of the database.
    - description: Optional description.
    Data engineers use this to set up data catalogs for structured data.
    """
    try:
        glue_client.create_database(
            DatabaseInput={
                'Name': database_name,
                'Description': description
            }
        )
        print(f"Database '{database_name}' created successfully.")
    except Exception as e:
        print(f"Error creating database: {e}")

# Function to list Glue tables in a database
def list_tables(database_name):
    """
    Lists tables in a specified Glue database.
    Tables represent data structures, often pointing to S3 or other sources.
    Parameters:
    - database_name: Name of the database.
    """
    try:
        response = glue_client.get_tables(DatabaseName=database_name)
        print(f"Tables in database '{database_name}':")
        for table in response['TableList']:
            print(f"  - {table['Name']}: {table['StorageDescriptor']['Location']}")
    except Exception as e:
        print(f"Error listing tables: {e}")

# Function to create a Glue crawler
def create_crawler(crawler_name, database_name, s3_targets, role_arn):
    """
    Creates a Glue crawler to discover data schema and populate the catalog.
    Parameters:
    - crawler_name: Name of the crawler.
    - database_name: Target database for discovered tables.
    - s3_targets: List of S3 paths to crawl (e.g., [{'Path': 's3://bucket/path'}]).
    - role_arn: IAM role ARN for the crawler to assume.
    Crawlers automate schema discovery from data sources.
    """
    try:
        glue_client.create_crawler(
            Name=crawler_name,
            Role=role_arn,
            DatabaseName=database_name,
            Targets={'S3Targets': s3_targets}
        )
        print(f"Crawler '{crawler_name}' created successfully.")
    except Exception as e:
        print(f"Error creating crawler: {e}")

# Function to start a Glue crawler
def start_crawler(crawler_name):
    """
    Starts a Glue crawler to run and update the catalog.
    Parameters:
    - crawler_name: Name of the crawler to start.
    This initiates the data discovery process.
    """
    try:
        glue_client.start_crawler(Name=crawler_name)
        print(f"Crawler '{crawler_name}' started.")
    except Exception as e:
        print(f"Error starting crawler: {e}")

# Function to create a Glue ETL job
def create_job(job_name, role_arn, script_location, command):
    """
    Creates a Glue ETL job for data processing.
    Parameters:
    - job_name: Name of the job.
    - role_arn: IAM role ARN for the job.
    - script_location: S3 path to the ETL script.
    - command: Command to run the job (e.g., {'Name': 'glueetl', 'ScriptLocation': script_location}).
    Jobs execute ETL logic on data.
    """
    try:
        glue_client.create_job(
            Name=job_name,
            Role=role_arn,
            Command=command,
            DefaultArguments={'--job-bookmark-option': 'job-bookmark-enable'}
        )
        print(f"Job '{job_name}' created successfully.")
    except Exception as e:
        print(f"Error creating job: {e}")

# Function to start a Glue job
def start_job(job_name, arguments={}):
    """
    Starts a Glue ETL job.
    Parameters:
    - job_name: Name of the job to start.
    - arguments: Optional job arguments.
    This runs the ETL process.
    """
    try:
        response = glue_client.start_job_run(JobName=job_name, Arguments=arguments)
        print(f"Job '{job_name}' started with run ID: {response['JobRunId']}")
    except Exception as e:
        print(f"Error starting job: {e}")

# Example usage (uncomment to run; replace with actual values)
# list_databases()
# create_database('my_glue_db', 'Database for data engineering')
# list_tables('my_glue_db')
# create_crawler('my_crawler', 'my_glue_db', [{'Path': 's3://my-bucket/data/'}], 'arn:aws:iam::123456789012:role/GlueRole')
# start_crawler('my_crawler')
# create_job('my_etl_job', 'arn:aws:iam::123456789012:role/GlueRole', 's3://my-bucket/scripts/etl.py', {'Name': 'glueetl', 'ScriptLocation': 's3://my-bucket/scripts/etl.py'})
# start_job('my_etl_job')

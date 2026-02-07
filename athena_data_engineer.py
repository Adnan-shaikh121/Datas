# athena_data_engineer.py
# This script demonstrates common AWS Athena operations for a data engineer using boto3.
# Athena is a serverless, interactive query service to analyze data in Amazon S3 using standard SQL.
# Prerequisites: Install boto3 via pip (pip install boto3), and configure AWS credentials (aws configure).

import boto3  # Import boto3 library to interact with AWS services
import time  # For waiting on query execution

# Create an Athena client
# This client allows us to perform operations like running queries, managing databases, and retrieving results.
athena_client = boto3.client('athena')  # 'athena' specifies the service; client provides low-level access

# Function to list Athena databases
def list_databases(catalog_name='AwsDataCatalog'):
    """
    Lists all databases in the specified Athena catalog.
    Parameters:
    - catalog_name: Name of the data catalog (default: AwsDataCatalog).
    Databases organize tables for querying.
    """
    try:
        response = athena_client.list_databases(CatalogName=catalog_name)
        print("Athena Databases:")
        for db in response['DatabaseList']:
            print(f"  - {db['Name']}")
    except Exception as e:
        print(f"Error listing databases: {e}")

# Function to create an Athena database
def create_database(database_name, catalog_name='AwsDataCatalog'):
    """
    Creates a new database in Athena.
    Parameters:
    - database_name: Name of the database.
    - catalog_name: Name of the data catalog.
    Useful for setting up query namespaces.
    """
    try:
        query = f"CREATE DATABASE {database_name};"
        athena_client.start_query_execution(
            QueryString=query,
            QueryExecutionContext={'Database': 'default'},  # Use default or specify
            ResultConfiguration={'OutputLocation': 's3://your-query-results-bucket/'}
        )
        print(f"Database '{database_name}' creation initiated.")
    except Exception as e:
        print(f"Error creating database: {e}")

# Function to list tables in a database
def list_tables(database_name, catalog_name='AwsDataCatalog'):
    """
    Lists tables in a specified Athena database.
    Parameters:
    - database_name: Name of the database.
    - catalog_name: Name of the data catalog.
    Tables represent data structures for querying.
    """
    try:
        response = athena_client.list_table_metadata(CatalogName=catalog_name, DatabaseName=database_name)
        print(f"Tables in database '{database_name}':")
        for table in response['TableMetadataList']:
            print(f"  - {table['Name']}")
    except Exception as e:
        print(f"Error listing tables: {e}")

# Function to run a query and get results
def run_query(query_string, database_name, output_location):
    """
    Executes a SQL query in Athena and retrieves results.
    Parameters:
    - query_string: The SQL query to run.
    - database_name: Database context for the query.
    - output_location: S3 location for query results.
    Returns query execution ID and waits for completion.
    """
    try:
        response = athena_client.start_query_execution(
            QueryString=query_string,
            QueryExecutionContext={'Database': database_name},
            ResultConfiguration={'OutputLocation': output_location}
        )
        query_execution_id = response['QueryExecutionId']
        print(f"Query started with ID: {query_execution_id}")

        # Wait for query to complete
        while True:
            status_response = athena_client.get_query_execution(QueryExecutionId=query_execution_id)
            status = status_response['QueryExecution']['Status']['State']
            if status in ['SUCCEEDED', 'FAILED', 'CANCELLED']:
                break
            print("Query running...")
            time.sleep(5)  # Wait 5 seconds before checking again

        if status == 'SUCCEEDED':
            # Get results
            results_response = athena_client.get_query_results(QueryExecutionId=query_execution_id)
            print("Query Results:")
            for row in results_response['ResultSet']['Rows']:
                print([col.get('VarCharValue', '') for col in row['Data']])
        else:
            print(f"Query failed with status: {status}")
    except Exception as e:
        print(f"Error running query: {e}")

# Function to create a table in Athena
def create_table(table_name, database_name, s3_location, column_definitions, output_location):
    """
    Creates a table in Athena by running a CREATE TABLE query.
    Parameters:
    - table_name: Name of the table.
    - database_name: Database for the table.
    - s3_location: S3 path for the data.
    - column_definitions: List of column definitions (e.g., "col1 string, col2 int").
    - output_location: S3 location for query results.
    Tables define schema for data in S3.
    """
    try:
        columns = ', '.join(column_definitions)
        query = f"""
        CREATE EXTERNAL TABLE {table_name} (
            {columns}
        )
        STORED AS PARQUET
        LOCATION '{s3_location}'
        TBLPROPERTIES ('has_encrypted_data'='false');
        """
        run_query(query, database_name, output_location)
        print(f"Table '{table_name}' creation attempted.")
    except Exception as e:
        print(f"Error creating table: {e}")

# Example usage (uncomment to run; replace with actual values)
# list_databases()
# create_database('my_athena_db')
# list_tables('my_athena_db')
# run_query("SELECT * FROM my_table LIMIT 10;", 'my_athena_db', 's3://my-results-bucket/')
# create_table('my_table', 'my_athena_db', 's3://my-data-bucket/data/', ['id int', 'name string'], 's3://my-results-bucket/')

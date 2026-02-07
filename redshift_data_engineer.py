# redshift_data_engineer.py
# This script demonstrates common AWS Redshift operations for a data engineer using boto3.
# Redshift is a fully managed, petabyte-scale data warehouse service in the cloud.
# Prerequisites: Install boto3 via pip (pip install boto3), and configure AWS credentials (aws configure).

import boto3  # Import boto3 library to interact with AWS services
import time  # For waiting on cluster operations

# Create Redshift clients
# 'redshift' client for cluster management, 'redshift-data' for running queries.
redshift_client = boto3.client('redshift')  # For cluster operations
redshift_data_client = boto3.client('redshift-data')  # For data operations like queries

# Function to list Redshift clusters
def list_clusters():
    """
    Lists all Redshift clusters in the account.
    Useful for data engineers to see available data warehouses.
    """
    try:
        response = redshift_client.describe_clusters()
        print("Redshift Clusters:")
        for cluster in response['Clusters']:
            print(f"  - {cluster['ClusterIdentifier']}: Status {cluster['ClusterStatus']}")
    except Exception as e:
        print(f"Error listing clusters: {e}")

# Function to create a Redshift cluster
def create_cluster(cluster_identifier, db_name, master_username, master_password, node_type, number_of_nodes, role_arn):
    """
    Creates a new Redshift cluster.
    Parameters:
    - cluster_identifier: Unique name for the cluster.
    - db_name: Name of the default database.
    - master_username: Master user name.
    - master_password: Master user password.
    - node_type: Type of nodes (e.g., 'dc2.large').
    - number_of_nodes: Number of compute nodes.
    - role_arn: IAM role ARN for the cluster.
    This sets up a data warehouse for large-scale analytics.
    """
    try:
        redshift_client.create_cluster(
            ClusterIdentifier=cluster_identifier,
            DBName=db_name,
            MasterUsername=master_username,
            MasterUserPassword=master_password,
            NodeType=node_type,
            NumberOfNodes=number_of_nodes,
            IamRoles=[role_arn]
        )
        print(f"Cluster '{cluster_identifier}' creation initiated.")
    except Exception as e:
        print(f"Error creating cluster: {e}")

# Function to run a query on Redshift
def run_query(cluster_identifier, database, db_user, sql_query):
    """
    Executes a SQL query on a Redshift cluster.
    Parameters:
    - cluster_identifier: ID of the cluster.
    - database: Database name.
    - db_user: Database user.
    - sql_query: The SQL query string.
    Returns query ID and waits for completion.
    """
    try:
        response = redshift_data_client.execute_statement(
            ClusterIdentifier=cluster_identifier,
            Database=database,
            DbUser=db_user,
            Sql=sql_query
        )
        query_id = response['Id']
        print(f"Query started with ID: {query_id}")

        # Wait for query to complete
        while True:
            status_response = redshift_data_client.describe_statement(Id=query_id)
            status = status_response['Status']
            if status in ['FINISHED', 'FAILED', 'ABORTED']:
                break
            print("Query running...")
            time.sleep(5)

        if status == 'FINISHED':
            # Get results (for simplicity, print first few rows)
            results_response = redshift_data_client.get_statement_result(Id=query_id)
            print("Query Results:")
            for row in results_response['Records'][:10]:  # Limit to first 10 rows
                print([col.get('stringValue', col.get('longValue', col.get('doubleValue', 'N/A'))) for col in row])
        else:
            print(f"Query failed with status: {status}")
    except Exception as e:
        print(f"Error running query: {e}")

# Function to load data from S3 into Redshift
def load_data_from_s3(cluster_identifier, database, db_user, table_name, s3_path, iam_role):
    """
    Loads data from S3 into a Redshift table using COPY command.
    Parameters:
    - cluster_identifier: ID of the cluster.
    - database: Database name.
    - db_user: Database user.
    - table_name: Target table name.
    - s3_path: S3 path to the data (e.g., 's3://bucket/path/').
    - iam_role: IAM role ARN for S3 access.
    This is a common ETL operation for ingesting data.
    """
    try:
        sql_query = f"""
        COPY {table_name}
        FROM '{s3_path}'
        IAM_ROLE '{iam_role}'
        CSV;
        """
        run_query(cluster_identifier, database, db_user, sql_query)
        print(f"Data load initiated for table '{table_name}'.")
    except Exception as e:
        print(f"Error loading data: {e}")

# Function to delete a Redshift cluster
def delete_cluster(cluster_identifier, skip_final_snapshot=True):
    """
    Deletes a Redshift cluster.
    Parameters:
    - cluster_identifier: ID of the cluster to delete.
    - skip_final_snapshot: Whether to skip creating a final snapshot.
    Used for cleanup or decommissioning.
    """
    try:
        redshift_client.delete_cluster(
            ClusterIdentifier=cluster_identifier,
            SkipFinalClusterSnapshot=skip_final_snapshot
        )
        print(f"Cluster '{cluster_identifier}' deletion initiated.")
    except Exception as e:
        print(f"Error deleting cluster: {e}")

# Example usage (uncomment to run; replace with actual values)
# list_clusters()
# create_cluster('my-redshift-cluster', 'dev', 'admin', 'password123', 'dc2.large', 2, 'arn:aws:iam::123456789012:role/RedshiftRole')
# run_query('my-redshift-cluster', 'dev', 'admin', 'SELECT * FROM my_table LIMIT 10;')
# load_data_from_s3('my-redshift-cluster', 'dev', 'admin', 'my_table', 's3://my-bucket/data/', 'arn:aws:iam::123456789012:role/RedshiftRole')
# delete_cluster('my-redshift-cluster')

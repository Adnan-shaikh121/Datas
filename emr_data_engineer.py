# emr_data_engineer.py
# This script demonstrates common AWS EMR operations for a data engineer using boto3.
# EMR (Elastic MapReduce) is a managed big data platform for processing large datasets using frameworks like Hadoop, Spark, etc.
# Prerequisites: Install boto3 via pip (pip install boto3), and configure AWS credentials (aws configure).

import boto3  # Import boto3 library to interact with AWS services
import time  # For waiting on cluster operations

# Create an EMR client
# This client allows us to perform operations on EMR clusters, jobs, and related resources.
emr_client = boto3.client('emr')  # 'emr' specifies the service; client provides low-level access

# Function to list EMR clusters
def list_clusters():
    """
    Lists all EMR clusters in the account.
    Useful for data engineers to monitor running big data processing environments.
    """
    try:
        response = emr_client.list_clusters()
        print("EMR Clusters:")
        for cluster in response['Clusters']:
            print(f"  - {cluster['Id']}: {cluster['Name']} (Status: {cluster['Status']['State']})")
    except Exception as e:
        print(f"Error listing clusters: {e}")

# Function to create an EMR cluster
def create_cluster(cluster_name, release_label, instance_type, instance_count, service_role, ec2_key_name=None):
    """
    Creates a new EMR cluster for big data processing.
    Parameters:
    - cluster_name: Name of the cluster.
    - release_label: EMR release version (e.g., 'emr-6.4.0').
    - instance_type: EC2 instance type for nodes (e.g., 'm5.xlarge').
    - instance_count: Number of instances.
    - service_role: IAM role for EMR service.
    - ec2_key_name: Optional EC2 key pair name for SSH access.
    This sets up a cluster for running Hadoop/Spark jobs.
    """
    try:
        response = emr_client.run_job_flow(
            Name=cluster_name,
            ReleaseLabel=release_label,
            Instances={
                'MasterInstanceType': instance_type,
                'SlaveInstanceType': instance_type,
                'InstanceCount': instance_count,
                'Ec2KeyName': ec2_key_name,
                'KeepJobFlowAliveWhenNoSteps': True  # Keep cluster alive after steps complete
            },
            ServiceRole=service_role,
            Steps=[]  # No initial steps; can add later
        )
        cluster_id = response['JobFlowId']
        print(f"Cluster '{cluster_name}' created with ID: {cluster_id}")
        return cluster_id
    except Exception as e:
        print(f"Error creating cluster: {e}")
        return None

# Function to add a step (job) to an EMR cluster
def add_step(cluster_id, step_name, action_on_failure, hadoop_jar_step):
    """
    Adds a processing step (job) to an existing EMR cluster.
    Parameters:
    - cluster_id: ID of the EMR cluster.
    - step_name: Name of the step.
    - action_on_failure: Action if step fails (e.g., 'CONTINUE', 'TERMINATE_CLUSTER').
    - hadoop_jar_step: Configuration for the Hadoop/Spark job (dict with Jar, Args, etc.).
    Steps define the work to be done on the cluster.
    """
    try:
        emr_client.add_job_flow_steps(
            JobFlowId=cluster_id,
            Steps=[
                {
                    'Name': step_name,
                    'ActionOnFailure': action_on_failure,
                    'HadoopJarStep': hadoop_jar_step
                }
            ]
        )
        print(f"Step '{step_name}' added to cluster '{cluster_id}'.")
    except Exception as e:
        print(f"Error adding step: {e}")

# Function to describe cluster details
def describe_cluster(cluster_id):
    """
    Retrieves detailed information about an EMR cluster.
    Parameters:
    - cluster_id: ID of the cluster.
    Useful for monitoring cluster status and configuration.
    """
    try:
        response = emr_client.describe_cluster(ClusterId=cluster_id)
        cluster = response['Cluster']
        print(f"Cluster '{cluster['Name']}' (ID: {cluster_id}):")
        print(f"  Status: {cluster['Status']['State']}")
        print(f"  Master Public DNS: {cluster.get('MasterPublicDnsName', 'N/A')}")
    except Exception as e:
        print(f"Error describing cluster: {e}")

# Function to terminate an EMR cluster
def terminate_cluster(cluster_id):
    """
    Terminates an EMR cluster.
    Parameters:
    - cluster_id: ID of the cluster to terminate.
    Used to shut down resources and avoid costs.
    """
    try:
        emr_client.terminate_job_flows(JobFlowIds=[cluster_id])
        print(f"Cluster '{cluster_id}' termination initiated.")
    except Exception as e:
        print(f"Error terminating cluster: {e}")

# Example usage (uncomment to run; replace with actual values)
# list_clusters()
# cluster_id = create_cluster('my-emr-cluster', 'emr-6.4.0', 'm5.xlarge', 3, 'EMR_DefaultRole', 'my-key-pair')
# if cluster_id:
#     add_step(cluster_id, 'My Spark Job', 'CONTINUE', {'Jar': 'command-runner.jar', 'Args': ['spark-submit', 's3://my-bucket/scripts/my_script.py']})
#     describe_cluster(cluster_id)
#     # Wait or perform other operations
#     terminate_cluster(cluster_id)

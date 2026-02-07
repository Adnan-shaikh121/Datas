# rds_mysql_data_engineer.py
# This script demonstrates common AWS RDS MySQL operations for a data engineer using mysql-connector-python.
# RDS (Relational Database Service) provides managed MySQL databases on AWS.
# Prerequisites: Install mysql-connector-python via pip (pip install mysql-connector-python), and configure AWS credentials if needed.

import mysql.connector  # Import MySQL connector for database operations
from mysql.connector import Error  # For handling connection errors

# Function to connect to an RDS MySQL instance
def connect_to_rds(host, database, user, password, port=3306):
    """
    Establishes a connection to an RDS MySQL database.
    Parameters:
    - host: RDS endpoint (e.g., 'my-rds-instance.rds.amazonaws.com').
    - database: Name of the database.
    - user: Database username.
    - password: Database password.
    - port: Port number (default 3306 for MySQL).
    Returns connection object if successful.
    Data engineers use this to interact with relational data.
    """
    try:
        connection = mysql.connector.connect(
            host=host,
            database=database,
            user=user,
            password=password,
            port=port
        )
        if connection.is_connected():
            print("Connected to RDS MySQL database.")
            return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

# Function to create a table in MySQL
def create_table(connection, table_name, columns):
    """
    Creates a new table in the MySQL database.
    Parameters:
    - connection: Database connection object.
    - table_name: Name of the table to create.
    - columns: String defining columns (e.g., "id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255)").
    Tables define schema for structured data storage.
    """
    try:
        cursor = connection.cursor()
        create_query = f"CREATE TABLE {table_name} ({columns});"
        cursor.execute(create_query)
        connection.commit()
        print(f"Table '{table_name}' created successfully.")
    except Error as e:
        print(f"Error creating table: {e}")
    finally:
        if cursor:
            cursor.close()

# Function to insert data into a MySQL table
def insert_data(connection, table_name, columns, values):
    """
    Inserts data into a MySQL table.
    Parameters:
    - connection: Database connection object.
    - table_name: Name of the table.
    - columns: Tuple of column names (e.g., ('name', 'age')).
    - values: Tuple of values to insert (e.g., ('Alice', 30)).
    Used for loading data into relational tables.
    """
    try:
        cursor = connection.cursor()
        placeholders = ', '.join(['%s'] * len(values))
        insert_query = f"INSERT INTO {table_name} ({', '.join(columns)}) VALUES ({placeholders});"
        cursor.execute(insert_query, values)
        connection.commit()
        print(f"Data inserted into '{table_name}'.")
    except Error as e:
        print(f"Error inserting data: {e}")
    finally:
        if cursor:
            cursor.close()

# Function to query data from a MySQL table
def query_data(connection, query):
    """
    Executes a SELECT query and fetches results.
    Parameters:
    - connection: Database connection object.
    - query: SQL SELECT query string.
    Returns list of rows.
    Useful for retrieving and analyzing data.
    """
    try:
        cursor = connection.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()
        print(f"Query executed. Retrieved {len(rows)} rows:")
        for row in rows:
            print(row)
        return rows
    except Error as e:
        print(f"Error querying data: {e}")
        return []
    finally:
        if cursor:
            cursor.close()

# Function to update data in a MySQL table
def update_data(connection, table_name, set_clause, where_clause):
    """
    Updates data in a MySQL table.
    Parameters:
    - connection: Database connection object.
    - table_name: Name of the table.
    - set_clause: SET part of query (e.g., "age = 31").
    - where_clause: WHERE part of query (e.g., "id = 1").
    Used for modifying existing data.
    """
    try:
        cursor = connection.cursor()
        update_query = f"UPDATE {table_name} SET {set_clause} WHERE {where_clause};"
        cursor.execute(update_query)
        connection.commit()
        print(f"Data updated in '{table_name}'.")
    except Error as e:
        print(f"Error updating data: {e}")
    finally:
        if cursor:
            cursor.close()

# Function to delete data from a MySQL table
def delete_data(connection, table_name, where_clause):
    """
    Deletes data from a MySQL table.
    Parameters:
    - connection: Database connection object.
    - table_name: Name of the table.
    - where_clause: WHERE part of query (e.g., "id = 1").
    Used for removing data.
    """
    try:
        cursor = connection.cursor()
        delete_query = f"DELETE FROM {table_name} WHERE {where_clause};"
        cursor.execute(delete_query)
        connection.commit()
        print(f"Data deleted from '{table_name}'.")
    except Error as e:
        print(f"Error deleting data: {e}")
    finally:
        if cursor:
            cursor.close()

# Function to close the database connection
def close_connection(connection):
    """
    Closes the database connection.
    Parameters:
    - connection: Database connection object.
    Always close connections to free resources.
    """
    if connection and connection.is_connected():
        connection.close()
        print("Database connection closed.")

# Example usage (uncomment to run; replace with actual values)
# connection = connect_to_rds('my-rds-endpoint.rds.amazonaws.com', 'my_database', 'admin', 'password')
# if connection:
#     create_table(connection, 'users', 'id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), age INT')
#     insert_data(connection, 'users', ('name', 'age'), ('Alice', 30))
#     query_data(connection, 'SELECT * FROM users;')
#     update_data(connection, 'users', 'age = 31', 'id = 1')
#     delete_data(connection, 'users', 'id = 1')
#     close_connection(connection)
print("Hello Wolrd")
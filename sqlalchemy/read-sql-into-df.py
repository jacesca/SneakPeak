# pip install sqlalchemy pymysql pandas

import pandas as pd
from sqlalchemy import create_engine

def get_mysql_data(query, db_config):
    """
    Connect to MySQL and retrieve data into a pandas DataFrame.

    :param query: SQL query string.
    :param db_config: Dictionary containing MySQL connection parameters.
        Example: {
            'username': 'root',
            'password': 'password',
            'host': 'localhost',
            'port': '3306',
            'database': 'mydb'
        }
    :return: Pandas DataFrame containing the query results.
    """
    # Construct connection string for SQLAlchemy
    connection_string = f"mysql+pymysql://{db_config['username']}:{db_config['password']}@{db_config['host']}:{db_config['port']}/{db_config['database']}"

    # Create an engine
    engine = create_engine(connection_string)

    # Efficiently query the database and load results into a DataFrame
    with engine.connect() as connection:
        df = pd.read_sql(query, connection)
    
    return df


# Example usage
if __name__ == "__main__":
    # Define your database credentials
    db_config = {
        'username': 'root',
        'password': 'your_password',
        'host': 'localhost',
        'port': '3306',
        'database': 'your_database'
    }
    
    # Define your SQL query
    query = "SELECT * FROM your_table"
    
    # Fetch data
    df = get_mysql_data(query, db_config)
    
    # Display the DataFrame
    print(df)

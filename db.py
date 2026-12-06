import psycopg
import os
from dotenv import load_dotenv

load_dotenv()
def get_connection():
    """
    Establishes a connection to the PostgreSQL database using psycopg.
    The connection parameters are retrieved from environment variables.

    Returns:
        psycopg.Connection: A connection object to the PostgreSQL database.
    """
    # Retrieve database connection parameters from environment variables
    connection_result = psycopg.connect(
        host = os.getenv("db_host","localhost"),  # we added a default value for host as local will refer to container itself not the host machine.
        port = int(os.getenv("db_port") or 5432),
        dbname = os.getenv("db_name"),
        user = os.getenv("db_user"),
        password = os.getenv("db_password")
    )

    return connection_result
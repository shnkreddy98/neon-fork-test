"""Database connection module for DVD Rental application."""
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    """Create and return a database connection."""
    return psycopg2.connect(
        host=os.getenv('HOST'),
        database=os.getenv('DATABASE'),
        user=os.getenv('DB_USER'),
        password=os.getenv('PASSWORD'),
        sslmode='require'
    )


def execute_query(query, params=None):
    """Execute a query and return results as a list of dictionaries."""
    conn = get_connection()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(query, params or ())
            conn.commit()  # Commit for INSERT, UPDATE, DELETE
            if cur.description:  # SELECT query or RETURNING clause
                return [dict(row) for row in cur.fetchall()]
            return []
    finally:
        conn.close()

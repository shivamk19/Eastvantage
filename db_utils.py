import sqlite3
import sys

def get_connection(db_path):
    try:
        conn = sqlite3.connect(db_path)
        return conn
    except sqlite3.Error as e:
        print(f"Database connection failed: {e}")
        sys.exit(1)

def close_connection(conn):
    try:
        if conn:
            conn.close()
    except Exception as e:
        print(f"Error closing connection: {e}")

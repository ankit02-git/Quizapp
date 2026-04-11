import sqlite3
import os

# 1. Get the absolute path to the directory containing this file (database/)
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

# 2. Go up one level to the backend/ folder
BASE_DIR = os.path.dirname(CURRENT_DIR)

# 3. Lock the database path to backend/medassist.db
DB_PATH = os.path.join(BASE_DIR, "medassist.db")

def get_connection():
    """Creates and returns a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)

    # This allows us to access columns by name (e.g., row['name'] instead of row[0])
    conn.row_factory = sqlite3.Row

    return conn
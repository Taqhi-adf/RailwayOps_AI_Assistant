# ============================================================
# RailwayOps AI Assistant - Database Connection
# ============================================================

import os
import sys

# Ensure project root is in PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from sqlalchemy import create_engine, text
from app.config import Config

# Initialize SQLAlchemy Engine
engine = create_engine(Config.DATABASE_URL)


def test_database_connection():
    """Tests the database connection with a simple SELECT 1 query."""
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return {"connected": True, "error": None}
    except Exception as e:
        return {"connected": False, "error": str(e)}


def check_db_connection():
    """Alias for test_database_connection."""
    return test_database_connection()


def execute_read_query(query: str, params: dict = None):
    """Executes a read-only SQL query and returns dictionary rows."""
    with engine.connect() as conn:
        result = conn.execute(text(query), params or {})
        # Convert row tuples into dictionaries for readable tool output
        mappings = result.mappings().all()
        return [dict(row) for row in mappings]


if __name__ == "__main__":
    print(test_database_connection())
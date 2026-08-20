# ============================================================
# RailwayOps AI Assistant - Database Schema Information
# ============================================================

import os
import sys

# Ensure project root is in PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from sqlalchemy import inspect
from app.db.connection import engine


def get_schema_context() -> str:
    """Inspects the database schema and generates a formatted text 
    representation of tables and columns for the SQL generator prompt.
    """
    try:
        inspector = inspect(engine)
        tables = inspector.get_table_names()

        if not tables:
            return "No tables found in the database."

        schema_str = []
        for table in tables:
            schema_str.append(f"Table: {table}")
            columns = inspector.get_columns(table)
            for col in columns:
                col_type = str(col["type"])
                schema_str.append(f"  - {col['name']} ({col_type})")
            schema_str.append("")  # Empty line separator

        return "\n".join(schema_str)

    except Exception as e:
        # Fallback basic schema description if dynamic inspection encounters permission issues
        return f"Error reading schema dynamically: {str(e)}"


if __name__ == "__main__":
    print(get_schema_context())
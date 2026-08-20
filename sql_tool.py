# ============================================================
# RailwayOps AI Assistant - SQL Tool
# ============================================================

import os
import sys

# Ensure project root is in PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from langchain_core.tools import tool
from app.db.connection import execute_read_query
from app.db.schema_info import get_schema_context
from app.llm import get_llm


@tool
def execute_natural_language_sql(query: str) -> str:
    """Translates a natural language question about railway operations into SQL, 
    executes the query against the database, and returns the formatted results.
    """
    try:
        # Get schema context for prompt
        schema = get_schema_context()
        llm = get_llm(temperature=0)

        prompt = f"""
You are a SQL expert. Translate the user request into a single valid T-SQL query for Microsoft SQL Server.

Database Schema:
{schema}

User Request: {query}

IMPORTANT RULES:
1. Generate ONLY the raw T-SQL query inside a code snippet or plain text.
2. Only write SELECT queries (READ ONLY).
3. Do not include markdown headers or detailed explanations, only the query.
"""
        response = llm.invoke(prompt)
        raw_sql = response.content.strip().replace("```sql", "").replace("```", "").strip()

        # Execute read query
        results = execute_read_query(raw_sql)
        
        if not results:
            return "No records found matching the query."

        return f"SQL Executed:\n{raw_sql}\n\nResults:\n{results}"

    except Exception as e:
        return f"Error executing database tool: {str(e)}"
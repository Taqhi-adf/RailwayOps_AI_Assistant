# ============================================================
# RailwayOps AI Assistant - Railway SOP & Incident Tools
# ============================================================

import os
import sys

# Ensure project root is in PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from langchain_core.tools import tool
from langchain_community.vectorstores import FAISS
from app.config import Config
from app.llm import get_embeddings
from app.db.connection import execute_read_query


@tool
def search_railway_knowledge(query: str) -> str:
    """Searches the railway safety SOP and operational guidelines knowledge base."""
    try:
        if not os.path.exists(Config.FAISS_INDEX_PATH):
            return "Knowledge base index not found. Please run document ingestion first."

        embeddings = get_embeddings()
        vector_store = FAISS.load_local(
            Config.FAISS_INDEX_PATH, 
            embeddings, 
            allow_dangerous_deserialization=True
        )
        
        docs = vector_store.similarity_search(query, k=3)
        if not docs:
            return "No matching SOP or safety guidelines found."

        return "\n\n".join([f"--- Document Chunk ---\n{doc.page_content}" for doc in docs])
    except Exception as e:
        return f"Error searching knowledge base: {str(e)}"


@tool
def get_open_incidents() -> str:
    """Retrieves all active open railway operational incidents."""
    try:
        sql = "SELECT * FROM Incidents WHERE status = 'Open' OR status = 'ACTIVE';"
        results = execute_read_query(sql)
        if not results:
            return "No active open incidents found."
        return str(results)
    except Exception as e:
        # Fallback response if Incidents table structure varies
        return f"Could not retrieve active incidents: {str(e)}"
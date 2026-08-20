# ============================================================
# RailwayOps AI - Connection Test
# ============================================================
import os
import sys

# Ensure project root is in PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.config import Config
from app.db.connection import test_database_connection
from app.llm import get_embeddings, get_llm


def test_ollama():
    print("\nTesting Ollama...")
    print(f"URL: {Config.OLLAMA_BASE_URL}")
    print(f"Model: {Config.OLLAMA_MODEL}")

    llm = get_llm(temperature=0)
    response = llm.invoke("Reply with exactly: RailwayOps Ollama OK")
    print("Response:", response.content)


def test_embeddings():
    print("\nTesting embeddings...")
    print(f"Model: {Config.OLLAMA_EMBEDDING_MODEL}")

    embeddings = get_embeddings()
    vector = embeddings.embed_query("railway signal communication failure")
    print(f"Embedding dimensions: {len(vector)}")


def test_sql():
    print("\nTesting SQL Server...")
    result = test_database_connection()

    if result.get("connected"):
        print("SQL Server: CONNECTED")
    else:
        print("SQL Server: FAILED")
        print("Error:", result.get("error", "Unknown error"))


if __name__ == "__main__":
    print("=" * 60)
    print("RailwayOps AI - Connection Tests")
    print("=" * 60)

    try:
        test_ollama()
    except Exception as exc:
        print(f"Ollama test failed: {exc}")

    try:
        test_embeddings()
    except Exception as exc:
        print(f"Embedding test failed: {exc}")

    try:
        test_sql()
    except Exception as exc:
        print(f"SQL test failed: {exc}")

    print("=" * 60)
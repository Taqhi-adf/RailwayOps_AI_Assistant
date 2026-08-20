
# ============================================================
# RailwayOps AI Assistant - Configuration
# ============================================================

import os
from pathlib import Path
from urllib.parse import quote_plus
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


class Config:
    # Application
    APP_NAME = os.getenv("APP_NAME", "RailwayOps AI Assistant")

    # Ollama
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen3:4b")
    OLLAMA_EMBEDDING_MODEL = os.getenv("OLLAMA_EMBEDDING_MODEL", "nomic-embed-text")

    # SQL Server
    MSSQL_SERVER = os.getenv("MSSQL_SERVER", "DESKTOP-611CV49")
    MSSQL_PORT = os.getenv("MSSQL_PORT", "1433")
    MSSQL_DATABASE = os.getenv("MSSQL_DATABASE", "RailwayAI")
    MSSQL_USERNAME = os.getenv("MSSQL_USERNAME", "railway_ai_reader")
    MSSQL_PASSWORD = os.getenv("MSSQL_PASSWORD", "StrongPassword123!")
    MSSQL_DRIVER = os.getenv("MSSQL_DRIVER", "ODBC Driver 17 for SQL Server")
    MSSQL_TRUST_SERVER_CERTIFICATE = os.getenv("MSSQL_TRUST_SERVER_CERTIFICATE", "yes")

    # RAG & Audit Paths
    _docs_env = os.getenv("DOCUMENTS_PATH", "data/documents").strip("r'\"")
    _faiss_env = os.getenv("FAISS_INDEX_PATH", "data/faiss_index").strip("r'\"")
    _log_env = os.getenv("LOG_FILE", "audit.log").strip("r'\"")

    DOCUMENTS_PATH = str(Path(_docs_env) if Path(_docs_env).is_absolute() else BASE_DIR / _docs_env)
    FAISS_INDEX_PATH = str(Path(_faiss_env) if Path(_faiss_env).is_absolute() else BASE_DIR / _faiss_env)
    LOG_FILE = str(Path(_log_env) if Path(_log_env).is_absolute() else BASE_DIR / _log_env)

    # ------------------------------------------------------------
    # DATABASE_URL defined directly inside class body
    # ------------------------------------------------------------
    _driver = quote_plus(MSSQL_DRIVER)
    _user = quote_plus(MSSQL_USERNAME)
    _pass = quote_plus(MSSQL_PASSWORD)

    DATABASE_URL = (
        f"mssql+pyodbc://{_user}:{_pass}@{MSSQL_SERVER}:{MSSQL_PORT}/{MSSQL_DATABASE}"
        f"?driver={_driver}&TrustServerCertificate={MSSQL_TRUST_SERVER_CERTIFICATE}"
    )

    @classmethod
    def get_db_connection_string(cls) -> str:
        return cls.DATABASE_URL
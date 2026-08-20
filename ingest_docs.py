# ============================================================
# RailwayOps AI Assistant - Run Document Ingestion
# ============================================================

import os
import sys

# Ensure project root is in PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.rag.ingest import run_ingestion

if __name__ == "__main__":
    run_ingestion()
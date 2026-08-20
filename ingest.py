# ============================================================
# RailwayOps AI Assistant - Document Ingestion (RAG)
# ============================================================

import os
import sys

# Ensure project root is in PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from langchain_community.document_loaders import DirectoryLoader, TextLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from app.config import Config
from app.llm import get_embeddings


def load_documents(docs_path: str):
    """Loads text and PDF documents from the specified directory."""
    if not os.path.exists(docs_path):
        print(f"Warning: Directory '{docs_path}' does not exist.")
        return []

    documents = []

    # Load .txt files
    try:
        txt_loader = DirectoryLoader(docs_path, glob="**/*.txt", loader_cls=TextLoader)
        documents.extend(txt_loader.load())
    except Exception as e:
        print(f"Error loading TXT files: {e}")

    # Load .pdf files
    try:
        pdf_loader = DirectoryLoader(docs_path, glob="**/*.pdf", loader_cls=PyPDFLoader)
        documents.extend(pdf_loader.load())
    except Exception as e:
        print(f"Error loading PDF files: {e}")

    return documents


def run_ingestion():
    """Main ingestion pipeline to build and save FAISS vector store."""
    print("=" * 60)
    print("Starting Document Ingestion...")
    print(f"Loading documents from: {Config.DOCUMENTS_PATH}")

    docs = load_documents(Config.DOCUMENTS_PATH)

    if not docs:
        print("No documents found to ingest. Please add .txt or .pdf files to data/documents.")
        return

    print(f"Loaded {len(docs)} document(s). Splitting into chunks...")

    # Split text into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = text_splitter.split_documents(docs)
    print(f"Created {len(chunks)} text chunks.")

    # Generate embeddings and build FAISS store
    print("Generating embeddings & creating FAISS index...")
    embeddings = get_embeddings()
    vector_store = FAISS.from_documents(chunks, embeddings)

    # Ensure output folder exists and save index
    os.makedirs(os.path.dirname(Config.FAISS_INDEX_PATH), exist_ok=True)
    vector_store.save_local(Config.FAISS_INDEX_PATH)

    print(f"FAISS index saved successfully to: {Config.FAISS_INDEX_PATH}")
    print("=" * 60)


if __name__ == "__main__":
    run_ingestion()
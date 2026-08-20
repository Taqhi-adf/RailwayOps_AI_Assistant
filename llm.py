# ============================================================
# RailwayOps AI Assistant - LLM & Embeddings
# ============================================================

import os
import sys

# Ensure project root is in PYTHONPATH when running script directly
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from langchain_ollama import ChatOllama, OllamaEmbeddings
from app.config import Config


def get_llm(temperature: float = 0):
    """Returns a ChatOllama instance configured with settings from Config."""
    return ChatOllama(
        base_url=Config.OLLAMA_BASE_URL,
        model=Config.OLLAMA_MODEL,
        temperature=temperature,
    )


def get_embeddings():
    """Returns an OllamaEmbeddings instance configured with settings from Config."""
    return OllamaEmbeddings(
        base_url=Config.OLLAMA_BASE_URL,
        model=Config.OLLAMA_EMBEDDING_MODEL,
    )


if __name__ == "__main__":
    llm = get_llm()
    print("Ollama LLM initialized successfully:", llm)
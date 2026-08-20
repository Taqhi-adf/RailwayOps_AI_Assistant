# ============================================================
# RailwayOps AI Assistant - FAISS Retriever
# ============================================================

from pathlib import Path

from langchain_community.vectorstores import FAISS

from app.config import Config
from app.llm import get_embeddings


# ============================================================
# Retriever
# ============================================================

def get_faiss_retriever():

    index_path = Path(
        Config.FAISS_INDEX_PATH
    )

    if not index_path.exists():

        return None

    embeddings = get_embeddings()

    vector_store = FAISS.load_local(

        str(index_path),

        embeddings,

        allow_dangerous_deserialization=True,
    )

    return vector_store.as_retriever(

        search_kwargs={
            "k": 4
        }
    )
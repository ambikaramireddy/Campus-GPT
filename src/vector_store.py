"""ChromaDB helpers: build, load and check the persisted vector store."""
import shutil
from langchain_chroma import Chroma
from langchain_core.documents import Document
from src.config import CHROMA_DIR, COLLECTION_NAME
from src.embeddings import get_embeddings


def store_exists() -> bool:
    return CHROMA_DIR.exists() and any(CHROMA_DIR.iterdir())


def build_store(chunks: list[Document]) -> Chroma:
    if CHROMA_DIR.exists():
        shutil.rmtree(CHROMA_DIR)  # rebuild from scratch to avoid duplicates
    return Chroma.from_documents(
        documents=chunks,
        embedding=get_embeddings(),
        collection_name=COLLECTION_NAME,
        persist_directory=str(CHROMA_DIR),
    )


def load_store() -> Chroma:
    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=str(CHROMA_DIR),
    )

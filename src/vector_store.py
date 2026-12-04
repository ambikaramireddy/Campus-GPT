import shutil

from langchain_chroma import Chroma

from src.config import CHROMA_DIR, COLLECTION_NAME


def store_exists():

    if not CHROMA_DIR.exists():
        return False

    try:
        from chromadb import PersistentClient

        client = PersistentClient(
            path=str(CHROMA_DIR)
        )

        collection = client.get_collection(
            name=COLLECTION_NAME
        )

        return collection.count() > 0

    except Exception:
        return False


def build_store(chunks, embeddings):

    if CHROMA_DIR.exists():
        shutil.rmtree(CHROMA_DIR)

    CHROMA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        persist_directory=str(CHROMA_DIR)
    )

    return vector_store


def load_store(embeddings):

    if not store_exists():
        raise ValueError(
            "ChromaDB database not found. Run ingestion first."
        )

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(CHROMA_DIR)
    )

    return vector_store


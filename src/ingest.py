"""Build the vector store from the PDFs in data/.

Run from the project folder:  python -m src.ingest
"""
from src.pdf_loader import load_all
from src.chunking import chunk_documents
from src.vector_store import build_store


def ingest(verbose: bool = True):
    docs = load_all()
    chunks = chunk_documents(docs)
    if verbose:
        rows = sum(1 for c in chunks if c.metadata["type"] == "table_row")
        print(f"Loaded {len(docs)} page-level documents")
        print(f"Created {len(chunks)} chunks ({rows} table rows, {len(chunks) - rows} text chunks)")
    store = build_store(chunks)
    if verbose:
        print("Vector store saved.")
    return store


if __name__ == "__main__":
    ingest()

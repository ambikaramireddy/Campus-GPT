from src.pdf_loader import load_all_pdfs
from src.chunking import chunk_documents
from src.embeddings import get_embeddings
from src.vector_store import build_store


def ingest(verbose=True, embeddings=None):

    if verbose:
        print("Starting PDF ingestion...")

    # Step 1: Load PDF documents
    documents = load_all_pdfs()

    if verbose:
        print(f"Loaded documents: {len(documents)}")

    # Step 2: Create chunks
    chunks = chunk_documents(documents)

    if verbose:
        print(f"Created chunks: {len(chunks)}")

    # Step 3: Generate embeddings
    if embeddings is None:
        embeddings = get_embeddings()

    # Step 4: Store embeddings in ChromaDB
    vector_store = build_store(
        chunks,
        embeddings
    )

    if verbose:
        print("ChromaDB created successfully.")

    return vector_store


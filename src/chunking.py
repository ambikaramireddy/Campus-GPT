"""Split normal text with RecursiveCharacterTextSplitter. Table rows stay whole."""
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.config import CHUNK_SIZE, CHUNK_OVERLAP


def chunk_documents(docs: list[Document]) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    table_rows = [d for d in docs if d.metadata.get("type") == "table_row"]
    text_docs = [d for d in docs if d.metadata.get("type") != "table_row"]
    text_chunks = splitter.split_documents(text_docs)

    chunks = table_rows + text_chunks
    for i, chunk in enumerate(chunks):
        chunk.metadata["chunk_id"] = i
        # Put the college and topic into the text so every chunk names its college.
        if chunk.metadata.get("type") == "text":
            chunk.page_content = (
                f"{chunk.metadata['college']} ({chunk.metadata['topic']}): "
                + chunk.page_content
            )
    return chunks

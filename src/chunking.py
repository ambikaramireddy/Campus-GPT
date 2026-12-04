from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.config import CHUNK_SIZE, CHUNK_OVERLAP, COLLEGE_NAME


def chunk_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = splitter.split_documents(documents)

    for index, chunk in enumerate(chunks):

        chunk.page_content = (
            f"College: {COLLEGE_NAME}\n"
            f"Topic: {chunk.metadata.get('source', 'General')}\n"
            f"{chunk.page_content}"
        )

        chunk.metadata["chunk_id"] = index

    return chunks

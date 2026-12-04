"""Hugging Face sentence-transformers embedding model."""
from langchain_huggingface import HuggingFaceEmbeddings
from src.config import EMBED_MODEL


def get_embeddings() -> HuggingFaceEmbeddings:
    return HuggingFaceEmbeddings(
        model_name=EMBED_MODEL,
        encode_kwargs={"normalize_embeddings": True},
    )

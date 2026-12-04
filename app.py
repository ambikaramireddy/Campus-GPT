
import streamlit as st

from src.config import (
    COLLEGE_NAME, EMBED_MODEL, GROQ_MODEL,
    CHUNK_SIZE, CHUNK_OVERLAP, TOP_K, COLLECTION_NAME
)
from src.embeddings import get_embeddings
from src.vector_store import load_store, store_exists
from src.ingest import ingest
from src.llm_client import get_llm
from src.rag_pipeline import answer_question, get_retrieval_k


st.set_page_config(
    page_title="CampusGPT",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 CampusGPT")
st.caption(f"College Information Assistant | {COLLEGE_NAME}")


@st.cache_resource(show_spinner="Preparing college knowledge base...")
def initialize_rag():
    embeddings = get_embeddings()

    if store_exists():
        vector_store = load_store(embeddings)
    else:
        vector_store = ingest(
            verbose=True,
            embeddings=embeddings
        )

    llm = get_llm()

    return vector_store, llm


chat_tab, about_tab = st.tabs([
    "💬 Chat",
    "⚙️ About Project"
])


with st.sidebar:
    st.header("CampusGPT")
    st.write("Ask questions about CBIT Proddatur.")

    st.subheader("Try asking")
    st.markdown("""
    - Tell me about CBIT.
    - How many seats are available in CSE?
    - What are the admission categories?
    - Which companies recruit students?
    - Explain the college facilities.
    """)

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()


if "messages" not in st.session_state:
    st.session_state.messages = []


with chat_tab:

    st.subheader("Ask Your College Questions")

    try:
        if "rag_ready" not in st.session_state:
            vector_store, llm = initialize_rag()

            st.session_state.vector_store = vector_store
            st.session_state.llm = llm
            st.session_state.rag_ready = True
        else:
            vector_store = st.session_state.vector_store
            llm = st.session_state.llm

        st.success("CampusGPT is ready!")

    except Exception as e:
        st.error(f"Unable to initialize CampusGPT: {e}")
        st.stop()

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            if message.get("sources"):
                with st.expander("Retrieved Sources"):
                    for source in message["sources"]:
                        st.markdown(
                            f"**{source['file']}** | Page: {source['page']}"
                        )
                        st.caption(source["text"])

    question = st.chat_input(
        "Ask anything about CBIT Proddatur..."
    )

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Searching college documents..."):

                try:
                    selected_k = get_retrieval_k(question)

                    answer, docs = answer_question(
                        question,
                        vector_store,
                        llm,
                        k=selected_k
                    )

                    st.markdown(answer)

                    sources = []

                    for doc in docs:
                        sources.append({
                            "file": doc.metadata.get("source", "Unknown"),
                            "page": doc.metadata.get("page", "Unknown"),
                            "text": doc.page_content[:350]
                        })

                    with st.expander("Retrieval Information"):
                        st.write(f"Selected Top-K: {selected_k}")
                        st.write(f"Retrieved Chunks: {len(docs)}")

                    if sources:
                        with st.expander("View Retrieved Sources"):
                            for source in sources:
                                st.markdown(f"**{source['file']}**")
                                st.caption(f"Page: {source['page']}")
                                st.write(source["text"])
                                st.divider()

                except Exception as e:
                    answer = f"Something went wrong: {e}"
                    sources = []
                    st.error(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "sources": sources
        })


with about_tab:

    st.header("About CampusGPT")

    st.write("""
    CampusGPT is an AI-powered college information assistant.
    It uses Retrieval-Augmented Generation (RAG) to retrieve
    relevant information from college PDFs and generate
    understandable answers.
    """)

    st.divider()

    st.subheader("Technology Stack")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Frontend:** Streamlit")
        st.write("**PDF Extraction:** PyMuPDF")
        st.write("**Text Splitting:** LangChain")
        st.write("**Embeddings:** Hugging Face")

    with col2:
        st.write("**Vector Database:** ChromaDB")
        st.write("**LLM Provider:** Groq")
        st.write(f"**LLM Model:** {GROQ_MODEL}")
        st.write("**Deployment:** Hugging Face Spaces")

    st.divider()

    st.subheader("Configuration")

    col1, col2, col3 = st.columns(3)

    col1.metric("Chunk Size", CHUNK_SIZE)
    col2.metric("Chunk Overlap", CHUNK_OVERLAP)
    col3.metric("Default Top-K", TOP_K)

    st.write(f"**Embedding Model:** {EMBED_MODEL}")
    st.write(f"**Collection:** {COLLECTION_NAME}")

    st.divider()

    st.subheader("RAG Workflow")

    st.code("""
College PDF Documents
        |
        v
PDF Extraction
        |
        v
Text Chunking
        |
        v
Hugging Face Embeddings
        |
        v
ChromaDB Vector Database
        |
        v
User Question
        |
        v
Question Embedding
        |
        v
Similarity Search
        |
        v
Top-K Retrieved Chunks
        |
        v
Context Preparation
        |
        v
Groq LLM
        |
        v
Natural Language Answer
    """)

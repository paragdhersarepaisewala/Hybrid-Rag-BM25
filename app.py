import hashlib
import os
from pathlib import Path
from uuid import uuid4

import streamlit as st
from dotenv import load_dotenv

from rag_engine import (
    build_chat_model,
    ingest_uploads,
    retrieve_context,
    answer_question,
)


ROOT = Path(__file__).parent
load_dotenv(ROOT / ".env")

st.set_page_config(page_title="Hybrid RAG Q&A", layout="wide")


def initialize_state():
    defaults = {
        "messages": [],
        "documents": [],
        "indexed_files": set(),
        "chroma_collection": f"rag-{uuid4().hex}",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


@st.cache_resource(show_spinner="Loading the local embedding model…")
def get_embeddings():
    from langchain_huggingface import HuggingFaceEmbeddings

    return HuggingFaceEmbeddings(
        model_name=os.getenv(
            "HUGGINGFACE_EMBEDDING_MODEL", "BAAI/bge-small-en-v1.5"
        ),
        model_kwargs={"device": os.getenv("EMBEDDING_DEVICE", "cpu")},
        encode_kwargs={"normalize_embeddings": True},
    )


@st.cache_resource(show_spinner="Initializing local Chroma DB…")
def get_vector_store(collection_name: str):
    from langchain_chroma import Chroma

    persist_dir = os.getenv("CHROMA_PERSIST_DIR", ".chroma").strip() or ".chroma"
    persist_path = Path(persist_dir)
    if not persist_path.is_absolute():
        persist_path = ROOT / persist_path
    return Chroma(
        collection_name=collection_name,
        embedding_function=get_embeddings(),
        persist_directory=str(persist_path.resolve()),
        collection_metadata={"hnsw:space": "cosine"},
    )


def render_sources(sources):
    with st.expander(f"Sources ({len(sources)} chunk(s))"):
        for source in sources:
            if isinstance(source, dict):
                with st.container(border=True):
                    st.markdown(f"**{source['label']}**")
                    st.code(source["excerpt"], language=None, wrap_lines=True)
            else:
                st.markdown(source)


initialize_state()

st.title("Hybrid RAG Q&A")
st.caption(
    "Ask questions grounded in your documents using BM25 + semantic search, "
    "with Gemini or a local OpenAI-compatible model."
)

with st.sidebar:
    st.header("Documents")
    uploads = st.file_uploader(
        "Add PDF, DOCX, TXT, or Markdown files",
        type=["pdf", "docx", "txt", "md", "markdown"],
        accept_multiple_files=True,
    )
    if st.button("Index selected files", disabled=not uploads, use_container_width=True):
        try:
            new_uploads = [
                upload
                for upload in uploads
                if f"{upload.name}:{hashlib.sha256(upload.getvalue()).hexdigest()}"
                not in st.session_state.indexed_files
            ]
            if not new_uploads:
                st.info("These files are already indexed in this session.")
            else:
                with st.spinner("Cleaning, chunking, and indexing documents…"):
                    chunks = ingest_uploads(new_uploads)
                    store = get_vector_store(st.session_state.chroma_collection)
                    store.add_documents(chunks)
                st.session_state.documents.extend(chunks)
                st.session_state.indexed_files.update(
                    f"{upload.name}:{hashlib.sha256(upload.getvalue()).hexdigest()}"
                    for upload in new_uploads
                )
                st.success(f"Indexed {len(chunks)} chunks from {len(new_uploads)} file(s).")
        except ValueError as exc:
            st.error(f"Could not index documents: {exc}")

    st.divider()
    st.header("Retrieval settings")
    use_bm25 = st.checkbox(
        "Include BM25 keyword search",
        value=True,
        help="Fuse keyword matches with Chroma semantic results for hybrid retrieval.",
    )
    st.header("Answer settings")
    provider = st.selectbox("Model provider", ["Local OpenAI-compatible", "Gemini"])
    model_name = st.text_input(
        "Model name",
        value=(
            os.getenv("LOCAL_MODEL_NAME", "local-model")
            if provider.startswith("Local")
            else os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
        ),
        key=f"model_name_{provider}",
        help="For local inference, use the model identifier configured by your server.",
    )
    source_filter = st.text_input(
        "Limit to filename (optional)",
        placeholder="e.g. handbook.pdf",
    ).strip()
    rerank_enabled = st.checkbox("Rerank results (downloads a cross-encoder)", value=False)
    if st.button("Clear chat history", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            render_sources(message["sources"])

question = st.chat_input("Ask a question about your indexed documents…")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            if not st.session_state.documents:
                raise ValueError("Upload and index at least one document before asking a question.")
            with st.spinner("Searching and drafting an answer…"):
                store = get_vector_store(st.session_state.chroma_collection)
                retrieved = retrieve_context(
                    question=question,
                    documents=st.session_state.documents,
                    vector_store=store,
                    source_filter=source_filter or None,
                    use_bm25=use_bm25,
                    rerank=rerank_enabled,
                )
                model = build_chat_model(
                    provider="gemini" if provider == "Gemini" else "local",
                    model_name=model_name,
                )
                result = answer_question(
                    question=question,
                    documents=retrieved,
                    history=st.session_state.messages[:-1],
                    model=model,
                )
            st.markdown(result["answer"])
            if result["sources"]:
                render_sources(result["sources"])
            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": result["answer"],
                    "sources": result["sources"],
                }
            )
        except ValueError as exc:
            error = f"Unable to answer: {exc}"
            st.error(error)
            st.session_state.messages.append({"role": "assistant", "content": error})

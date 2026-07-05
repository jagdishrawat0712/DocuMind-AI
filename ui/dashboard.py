"""
dashboard.py

Streamlit user interface for DocuMind AI.

Responsibilities:
- Upload PDF documents
- Process documents into the vector database
- Accept user questions
- Display AI-generated answers
- Display document citations

This module does NOT:
- Load PDFs directly
- Generate embeddings
- Search ChromaDB
- Call the LLM directly

It communicates only with the application pipelines.
"""

from pathlib import Path

import streamlit as st

from services.document_processor import process_document
from services.rag_pipeline import ask


# Directory where uploaded PDFs will be stored.
UPLOAD_FOLDER = Path("data/uploads")


def save_uploaded_file(uploaded_file) -> Path:
    """
    Save uploaded PDF to the uploads folder.

    Args:
        uploaded_file:
            Streamlit UploadedFile object.

    Returns:
        Path to the saved PDF.
    """

    UPLOAD_FOLDER.mkdir(
        parents=True,
        exist_ok=True,
    )

    pdf_path = UPLOAD_FOLDER / uploaded_file.name

    with open(pdf_path, "wb") as file:
        file.write(uploaded_file.getbuffer())

    return pdf_path


def display_citations(citations):
    """
    Display document citations.

    Duplicate pages are automatically removed.

    Args:
        citations:
            List of SearchResult objects.
    """

    if not citations:
        st.info("No citations available.")
        return

    st.subheader("📚 Sources")

    # Remove duplicate citations.
    seen = set()

    for citation in citations:

        key = (
            citation.source,
            citation.page_number,
        )

        if key in seen:
            continue

        seen.add(key)

        with st.expander(
            f"📄 {citation.source} • Page {citation.page_number}"
        ):
            st.write(citation.text)


def main():
    """
    Main Streamlit application.
    """

    # ---------------------------------------------------------
    # Configure Streamlit page
    # ---------------------------------------------------------

    st.set_page_config(
        page_title="DocuMind AI",
        page_icon="📚",
        layout="wide",
    )

    st.title("📚 DocuMind AI")
    st.caption("Production Ready Local RAG Assistant")

    # =========================================================
    # DOCUMENT INGESTION
    # =========================================================

    st.header("📄 Upload Document")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"],
    )

    if uploaded_file:

        pdf_path = save_uploaded_file(uploaded_file)

        st.success(
            f"Uploaded: {uploaded_file.name}"
        )

        if st.button(
            "🚀 Process Document",
            use_container_width=True,
        ):

            with st.spinner(
                "Processing document..."
            ):

                stats = process_document(pdf_path)

            st.success(
                "Document processed successfully!"
            )

            st.subheader("Processing Summary")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Pages",
                stats["pages"],
            )

            col2.metric(
                "Chunks",
                stats["chunks"],
            )

            col3.metric(
                "Stored",
                stats["stored"],
            )

    # =========================================================
    # QUESTION ANSWERING
    # =========================================================

    st.divider()

    st.header("💬 Ask Questions")

    question = st.text_input(
        "Ask anything about your documents"
    )

    if st.button(
        "🔍 Search",
        use_container_width=True,
    ):

        if not question.strip():

            st.warning(
                "Please enter a question."
            )

        else:

            with st.spinner(
                "Searching documents..."
            ):

                # RAGResult object
                result = ask(question)

            # -------------------------------------------------
            # Display AI Answer
            # -------------------------------------------------

            st.subheader("🤖 Answer")

            st.write(result.answer)

            st.divider()

            # -------------------------------------------------
            # Display Supporting Sources
            # -------------------------------------------------

            display_citations(result.citations)


# =============================================================
# Entry Point
# =============================================================

if __name__ == "__main__":
    main()
import streamlit as st
from pathlib import Path

from services.pdf_loader import load_pdf


def main():

    st.set_page_config(
        page_title="QueryDoc AI",
        page_icon="📚",
        layout="wide"
    )

    st.title("📚 QueryDoc AI")

    st.markdown("Production Ready Local RAG Assistant")

    uploaded_file = st.file_uploader(
        "Upload a PDF",
        type=["pdf"],
    )

    if uploaded_file:

        upload_folder = Path("data/uploads")

        upload_folder.mkdir(parents=True, exist_ok=True)

        pdf_path = upload_folder / uploaded_file.name

        with open(pdf_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success("PDF uploaded successfully.")

        if st.button("Process PDF"):

            pages = load_pdf(pdf_path)

            st.subheader("Document Information")

            st.write(f"**File:** {pdf_path.name}")

            st.write(f"**Total Pages:** {len(pages)}")

            st.divider()

            st.subheader("Debug View")

            for page in pages:

                st.markdown(f"### Page {page.page_number}")

                preview = (
                    page.text[:200] + "..."
                    if len(page.text) > 200
                    else page.text
                )

                st.text(preview)

                st.divider()
    


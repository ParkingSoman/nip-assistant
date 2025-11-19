import streamlit as st
import os
from pypdf import PdfReader

# nltk setup
import pathlib
import nltk
APP_ROOT = str(pathlib.Path(__file__).resolve().parents[1])
nltk_data_path = os.path.join(APP_ROOT, "nltk")
os.makedirs(nltk_data_path, exist_ok=True)
nltk.data.path.append(nltk_data_path)
nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)

st.title("Keyword Context Finder")

st.write("Upload PDFs and extract surrounding sentences for chosen keywords.")


# ---------------------------------------------------
# PDF Upload (shared with Page 1 if you want)
# ---------------------------------------------------
uploaded_files = st.file_uploader(
    "Upload one or more PDF documents",
    type=["pdf"],
    accept_multiple_files=True,
    key="keyword_pdfs"
)

# ---------------------------------------------------
# Keyword Input UI
# ---------------------------------------------------
st.subheader("Keyword Settings")

keywords_text = st.text_area(
    "Enter keywords (one per line):",
    placeholder="surveillance\nintelligence\nclassification"
)

context_size = st.number_input(
    "Number of context sentences (before and after each occurrence):",
    min_value=0,
    max_value=20,
    value=2,
    step=1
)

if not uploaded_files:
    st.warning("Please upload at least one PDF.")
    st.stop()

if st.button("Find Keyword Occurrences"):
    keywords = [k.strip() for k in keywords_text.splitlines() if k.strip()]

    if not keywords:
        st.warning("Please enter at least one keyword.")
        st.stop()

    st.info("Extracting text from PDFs...")

    # ---------------------------------------------------
    # Extract text from PDF
    # ---------------------------------------------------
    pdf_texts = {}

    for pdf in uploaded_files:
        reader = PdfReader(pdf)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + " "
        pdf_texts[pdf.name] = text

    # ---------------------------------------------------
    # Split into sentences
    # ---------------------------------------------------
    st.info("Splitting documents into sentences...")

    from nltk.tokenize import sent_tokenize

    pdf_sentences = {
        name: sent_tokenize(text) for name, text in pdf_texts.items()
    }

    # ---------------------------------------------------
    # Keyword search with context windows
    # ---------------------------------------------------
    st.info("Searching for keywords...")

    results = {}  # {pdf_name: {keyword: [windows]}}

    for pdf_name, sentences in pdf_sentences.items():
        results[pdf_name] = {}

        for kw in keywords:
            kw_lower = kw.lower()
            hits = []

            # Locate all sentence indices containing the keyword
            hit_indices = [
                i for i, s in enumerate(sentences)
                if kw_lower in s.lower()
            ]

            # Build windows & avoid duplicates via span merging
            windows = []
            last_end = -1  # to merge overlapping windows

            for idx in hit_indices:
                start = max(0, idx - context_size)
                end = min(len(sentences), idx + context_size + 1)

                # If new window overlaps previous, skip to avoid duplicates
                if start <= last_end:
                    continue

                window = " ".join(sentences[start:end])
                windows.append(window)
                last_end = end

            results[pdf_name][kw] = windows

    # ---------------------------------------------------
    # Display results (clean, modern UI)
    # ---------------------------------------------------
    st.success("Search complete!")

    st.markdown("## 📄 Results")

    for pdf_name, kw_data in results.items():
        # DO NOT CHANGE INDENTATION, Streamlit is sensitive and will render HTML as a literal codeblock
        pdf_header_html = f"""<div style="padding: 15px; border-radius: 8px;
            border: 1px solid rgba(255,255,255,0.1);
            margin-top: 25px;">
    <h2 style="margin-bottom: 5px;">📘 {pdf_name}</h2>
    <p style="color: #bbb; margin-top: -10px;">
        Keyword results for this document:
    </p>
</div>"""


        with st.container():
            st.markdown(pdf_header_html, unsafe_allow_html=True)

            # keywords inside a PDF
            for kw, windows in kw_data.items():

                st.markdown(f"""
                    <h3 style="margin-top: 20px;">🔎 Keyword: <span style="color:#79b8ff;">{kw}</span></h3>
                """, unsafe_allow_html=True)

                if not windows:
                    st.info("No occurrences found.")
                    continue

                # Show each window as a card
                for i, w in enumerate(windows, start=1):

                    st.markdown(f"""
                    <div style="
                        padding: 15px;
                        margin: 12px 0;
                        background-color: rgba(255,255,255,0.05);
                        border-radius: 8px;
                        border: 1px solid rgba(255,255,255,0.08);
                    ">
                        <p style="font-weight: bold; margin-bottom: 6px;">
                            Occurrence {i}
                        </p>
                        <p style="line-height: 1.55;">{w}</p>
                    </div>
                    """, unsafe_allow_html=True)

            st.markdown("---")

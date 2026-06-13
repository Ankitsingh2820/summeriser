import streamlit as st
import io
from PyPDF2 import PdfReader
from docx import Document
from summarizer import summarize_text
from quiz_summarizer import generate_questions
from utils import clean_text

st.set_page_config(page_title="Text Summarizer & Quiz Generator", page_icon="📝", layout="wide")

st.title("📝 Text Summarizer & Quiz Generator")
st.markdown("Upload a file or paste text to get an instant summary and practice questions.")

# --- Input ---
tab1, tab2 = st.tabs(["📂 Upload File", "✏️ Paste Text"])

raw_text = ""

with tab1:
    uploaded_file = st.file_uploader("Upload PDF, DOCX, or TXT", type=["pdf", "docx", "txt"])
    if uploaded_file:
        if uploaded_file.name.endswith(".pdf"):
            reader = PdfReader(io.BytesIO(uploaded_file.read()))
            raw_text = "\n".join(p.extract_text() or "" for p in reader.pages)
        elif uploaded_file.name.endswith(".docx"):
            doc = Document(io.BytesIO(uploaded_file.read()))
            raw_text = "\n".join(p.text for p in doc.paragraphs)
        elif uploaded_file.name.endswith(".txt"):
            raw_text = uploaded_file.read().decode("utf-8")
        raw_text = clean_text(raw_text)
        st.success(f"File loaded: {len(raw_text.split())} words")

with tab2:
    pasted = st.text_area("Paste your text here", height=250)
    if pasted.strip():
        raw_text = clean_text(pasted)

# --- Settings ---
st.divider()
col1, col2 = st.columns([1, 3])
with col1:
    ratio = st.slider("Summary length", min_value=10, max_value=60, value=30, step=5,
                      help="Percentage of original sentences to keep") / 100

# --- Run ---
if raw_text and st.button("🚀 Summarize", type="primary"):
    with st.spinner("Summarizing..."):
        summary = summarize_text(raw_text, summary_ratio=ratio)
        questions = generate_questions(summary)

    st.subheader("📄 Summary")
    st.write(summary if summary else "Could not generate a summary — try pasting more text.")

    st.download_button("⬇️ Download Summary", data=summary, file_name="summary.txt", mime="text/plain")

    if questions:
        st.divider()
        st.subheader("🧠 Practice Questions")
        for i, (qtype, question, _) in enumerate(questions, 1):
            with st.expander(f"Q{i} — {qtype}"):
                st.write(question)
elif not raw_text:
    st.info("Upload a file or paste text above to get started.")

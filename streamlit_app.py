import streamlit as st

from extractors.pdf_reader import read_pdf
from preprocessing.cleaner import clean_text
from preprocessing.chunker import chunk_text
from qna.generator import generate_questions

st.title("Multilingual Q&A Generation System")

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file:

    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    text = read_pdf("temp.pdf")

    text = clean_text(text)

    chunks = chunk_text(text)

    st.success(f"Total Chunks: {len(chunks)}")

    for i, chunk in enumerate(chunks):

        question = generate_questions(chunk)

        st.write(f"### Question {i+1}")

        st.write(question)
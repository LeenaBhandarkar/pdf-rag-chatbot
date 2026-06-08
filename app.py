import streamlit as st
from rag import read_pdf
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")

st.title("PDF RAG Chatbot")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:

    text = read_pdf(uploaded_file)

    question = st.text_input(
        "Ask a question about the PDF"
    )

    if question:

        prompt = f"""
        Answer based on this PDF content.

        PDF:
        {text[:5000]}

        Question:
        {question}
        """

        response = llm.invoke(prompt)

        st.write(response.content)
import streamlit as st
import pandas as pd

from fetch_data import fetch_wiki_data
from process_data import save_to_json, load_from_json, convert_to_documents
from vector_db import create_vector_db
from rag_chat import ask_question

st.title("📚 Wiki RAG Chatbot")

# Load Excel
df = pd.read_excel("input.xlsx", engine="openpyxl")
if st.button("Load Data"):
    all_data = []

    for _, row in df.iterrows():
        topic = row["Topic"]
        num = row["Docs"]

        data = fetch_wiki_data(topic, num)

        for d in data:
            all_data.append({"topic": topic, "content": d})

    save_to_json([d["content"] for d in all_data], topic)

    st.success("Data saved!")

    json_data = load_from_json()
    docs = convert_to_documents(json_data)

    db = create_vector_db(docs)

    st.session_state.db = db

# Chat
if "db" in st.session_state:
    question = st.text_input("Ask a question")

    if st.button("Ask"):
        answer = ask_question(st.session_state.db, question)
        st.write(answer)
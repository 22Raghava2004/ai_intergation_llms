from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

def create_vector_db(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    split_docs = splitter.split_documents(docs)

    embedding = OllamaEmbeddings(model="mxbai-embed-large")

    db = Chroma(
        collection_name="wiki_data",
        persist_directory="./db",
        embedding_function=embedding
    )

    db.add_documents(split_docs)

    return db
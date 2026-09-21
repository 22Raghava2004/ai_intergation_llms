#logic for emedding the document and then loking them up
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import os
import pandas as pd


df =pd.read_csv('realistic_restaurant_reviews.csv')
embedding=OllamaEmbeddings(model='mxbai-embed-large')

db_location='./chrome_langchain_db'
add_documents=not os.path.exists(db_location) #check if not exist false

if add_documents:
    documents=[]
    ids=[]

    for i,row in df.iterrows(): # this goes row by row in the documnet
        document=Document(
            page_content=row['Title']+''+row['Review'],
            metadata={'rating':row['Rating'],'date':row["Date"]},
            id=str(i)
        )
        ids.append(str(i))
        documents.append(document)

vector_store=Chroma(
    collection_name='resto_bar',# location collecton name
    persist_directory=db_location,# location
    embedding_function=embedding # embedding wiht olama
)



if add_documents:
    vector_store.add_documents(documents=documents,ids=ids)


retriever =vector_store.as_retriever(
    search_kwargs={'k':5}
)
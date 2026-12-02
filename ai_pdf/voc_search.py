#logic for emedding the document and then loking them up
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import os
import pandas as pd
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
db_location='ai_pdf./chrome_langchain_db'
 #check if not exist false

embedding=OllamaEmbeddings(model='mxbai-embed-large')

pdf_path='ai_pdf/harrypotter.pdf'

loader=PyPDFLoader(pdf_path)
# doc=loader.load() ---- use this idf a pdf is small in size


text_splitter=RecursiveCharacterTextSplitter(# is is a method to used to chunk the pdf 
    chunk_size=1000,
    chunk_overlap=200
)

#document=text_splitter.split_documents(doc)

vector_store=Chroma(
    collection_name='resto_bar',# location collecton name,useful when multiple pdf arestored
    persist_directory=db_location,# location
    embedding_function=embedding # embedding wiht olama
)



add_documents=not os.path.exists(db_location)
if add_documents: #if donstnt exist create a document and add it to the vector database
 # it a falsy true value if dosnt exist it become true
    batch=[]
    batch_size=50 # ths both create a empty batch

    for pages in loader.lazy_load(): # load pdf step by step # it opens a page one at a time
        if not pages.page_content.strip():
             # same falsy true if the strip is empty it return false so the if will make tit as true 
             #as it check the if conditon
            continue # skipps if empty page

        batch.append(pages) # collects pages until 50 

        if len(batch)>=batch_size:
            split_doc=text_splitter.split_documents(batch)


            vector_store.add_documents(split_doc)
            batch=[]
            print('50 done')


retriever =vector_store.as_retriever( 
    # create a retriver to the croma db used to retrive data later when 
    #retrive .invoke(question)is called
    search_kwargs={'k':5}
    # searches 5 most relevant chunks fro vectoredatabase for the data
)
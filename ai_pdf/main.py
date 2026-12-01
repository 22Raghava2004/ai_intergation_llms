import os

from dotenv import load_dotenv
from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from voc_search import retriever

load_dotenv()

model_name = os.getenv('OLLAMA_MODEL', 'llama3.2')
model = OllamaLLM(model=model_name)
template="""
you are a story teller with a story at a good person with a given data
 atime with the given {reviews}
here is the question u asked :{question}
"""
prompt=ChatPromptTemplate.from_template(template)
chain =prompt|model
while True:
    question = input('ask your question q to quit')
    print("\n\n")
    if question.lower()=='q':
        break

    din_reviews=retriever.invoke(question)
    # this check the chunk for the most relevant data
    # and return the data in the form of doc with page content
    reviews='\n\n'.join([ doc.page_content for doc in din_reviews])
    # the returned document is list of documents and tbhe contentof the document
    # is extracted and the content in the document is joined and taken in text form in a array
    result=chain.invoke({'reviews':reviews,'question':question})
    # the result variable uses tehe retrived document content of strin and the 
    #question invokes and send as prompt to the ollama model or which ever model is used 
    # the result is pronted
    print(result)
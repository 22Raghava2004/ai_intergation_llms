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
    reviews='\n\n'.join([ doc.page_content for doc in din_reviews])
    result=chain.invoke({'reviews':reviews,'question':question})
    print(result)
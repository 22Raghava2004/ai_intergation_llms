from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vec_search import retriever
model =OllamaLLM(model='llama3.2')
template="""
you are a expert in answering question about resturant explaining 
about their reviews and food options and their drawbacks

here are the relevant reviews:{reviews}
here is the question u asked :{question}
"""
prompt=ChatPromptTemplate.from_template(template)
chain =prompt|model
while True:
    question = input('ask your question q to quit')
    print("\n\n")
    if question.lower()=='q':
        break

    reviews=retriever.invoke(question)
    result=chain.invoke({'reviews':reviews,'question':question})
    print(result)
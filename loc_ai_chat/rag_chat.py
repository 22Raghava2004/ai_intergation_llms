from langchain_ollama import OllamaLLM

def ask_question(db, question):
    retriever = db.as_retriever(search_kwargs={"k": 3})

    docs = retriever.invoke(question)
    context = "\n\n".join([d.page_content for d in docs])

    model = OllamaLLM(model="llama3.2")

    prompt = f"""
    Answer only from this:
    {context}

    Question: {question}
    """

    return model.invoke(prompt)
import json
from langchain_core.documents import Document

def save_to_json(data, topic):
    formatted = [{"topic": topic, "content": d} for d in data]

    with open("data.json", "w") as f:
        json.dump(formatted, f)


def load_from_json():
    with open("data.json", "r") as f:
        return json.load(f)


def convert_to_documents(data):
    docs = [
        Document(page_content=item["content"], metadata={"topic": item["topic"]})
        for item in data
    ]
    return docs
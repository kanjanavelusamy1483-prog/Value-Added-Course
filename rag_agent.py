
import json
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
KNOWLEDGE_FILE = os.path.join(
    BASE_DIR, "data", "knowledge_base.json"
)


def load_knowledge():
    try:
        with open(KNOWLEDGE_FILE, encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def tokenize(text):
    return set(re.findall(r"[a-zA-Z0-9]+", text.lower()))


def retrieve_information(question):
    question_words = tokenize(question)
    results = []

    for item in load_knowledge():
        text = item.get("title", "") + " " + item.get("content", "")
        score = len(question_words & tokenize(text))

        if score:
            results.append((score, item))

    results.sort(key=lambda x: x[0], reverse=True)
    return [item for score, item in results[:3]]


def answer_question(question):
    if not question.strip():
        return {"text": "Please enter your question.", "sources": []}

    results = retrieve_information(question)

    if not results:
        return {
            "text": "Relevant information was not found. Please check the official exam notification.",
            "sources": []
        }

    answer = "\n\n".join(
        item["title"] + "\n" + item["content"]
        for item in results
    )

    sources = [
        {"title": item["title"], "url": item["source"]}
        for item in results if item.get("source")
    ]

    return {"text": answer, "sources": sources}
  

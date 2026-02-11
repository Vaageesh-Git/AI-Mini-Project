import os
from dotenv import load_dotenv
from groq import Groq

from ingest import load_evidence
from vector_store import build_vector_store, search


load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def build_context(documents):
    """
    Converts retrieved documents into a citation-aware context string
    """
    context = ""
    for doc in documents:
        context += f"[Source: {doc['source']}]\n"
        context += doc["content"].strip() + "\n\n"
    return context


def ask_llm(question, context):
    """
    Sends question + evidence to Groq LLM
    """
    prompt = f"""
            You are a cold case detective AI.

            Rules:
            - Answer ONLY using the evidence provided below.
            - If the answer is not in the evidence, say "Insufficient evidence".
            - ALWAYS cite the source file names explicitly.

            Evidence:
            {context}

            Question:
            {question}

            Answer (with citations):
        """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    documents = load_evidence("evidence")
    index, _ = build_vector_store(documents)
    question = "What color was the car and when did the incident occur?"
    retrieved_docs = search(index, documents, question, top_k=3)
    context = build_context(retrieved_docs)
    answer = ask_llm(question, context)

    print("\nFINAL ANSWER:\n")
    print(answer)

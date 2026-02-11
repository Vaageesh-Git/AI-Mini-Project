from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

from ingest import load_evidence


def build_vector_store(documents):
    model = SentenceTransformer("all-MiniLM-L6-v2")

    texts = [doc["content"] for doc in documents]
    embeddings = model.encode(texts) # This converts text → vectors.

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings))

    return index, embeddings


def search(index, documents, query, top_k=1):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    query_embedding = model.encode([query])

    distances, indices = index.search(query_embedding, top_k)

    results = []
    for idx in indices[0]:
        results.append(documents[idx])

    return results


if __name__ == "__main__":
    docs = load_evidence("evidence")
    index, _ = build_vector_store(docs)

    query = "What color was the car?"
    results = search(index, docs, query)
    # results = search(index, docs, query, top_k=2)

    # for r in results:
    #     print(r)


    print("Search result:\n")
    print(results[0])

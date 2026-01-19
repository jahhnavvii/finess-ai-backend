from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

DOCUMENTS = []
EMBEDDINGS = []

def add_documents(texts: list[str]):
    global DOCUMENTS, EMBEDDINGS

    embeddings = model.encode(texts)
    DOCUMENTS.extend(texts)
    EMBEDDINGS.extend(embeddings)

def retrieve(query: str, top_k: int = 3) -> str:
    if not DOCUMENTS:
        return ""

    query_embedding = model.encode([query])[0]

    sims = []
    for emb in EMBEDDINGS:
        sim = np.dot(query_embedding, emb) / (
            np.linalg.norm(query_embedding) * np.linalg.norm(emb)
        )
        sims.append(sim)

    top_indices = np.argsort(sims)[-top_k:][::-1]
    return "\n".join(DOCUMENTS[i] for i in top_indices)
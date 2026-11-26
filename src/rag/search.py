import numpy as np

from rag.embedder import embed_query

def search(query, chunks, vectors, k = 5):

    q = embed_query(query)

    scores = vectors @ q

    best = np.argsort(-scores)[:k]

    results = []

    for i in best:
        results.append({
            "score": float(scores[i]),
            "chunk": chunks[i]
        })
    return results
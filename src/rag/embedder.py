from functools import lru_cache

from sentence_transformers import SentenceTransformer

MODEL_NAME = "intfloat/multilingual-e5-small"


@lru_cache(maxsize=1)
def get_model():
    return SentenceTransformer(MODEL_NAME)


def chunk_to_passage(chunk):
    return f"passage: {chunk['section']}\n{chunk['text']}"


def embed_chunks(chunks):
    passages = [chunk_to_passage(c) for c in chunks]
    return get_model().encode(passages, normalize_embeddings=True, show_progress_bar=True)


def embed_query(question):
    return get_model().encode("query: " + question, normalize_embeddings=True)
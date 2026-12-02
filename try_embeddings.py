from sentence_transformers import SentenceTransformer

model = SentenceTransformer('intfloat/multilingual-e5-small')

texts = [
    "passage: Routerul ascunde adresele IP private în spatele unei adrese publice.",
    "passage: DNS traduce numele de domenii în adrese IP.",
    "passage: Pisica doarme pe canapea.",
]

query = "query: imi place dns"

vectors = model.encode(texts,normalize_embeddings=True)
q = model.encode(query,normalize_embeddings=True)

print("Forma: ",vectors.shape)
print("first 5: ",vectors[0][:5])

scores = vectors @ q

for text, score in zip(texts, scores):
    print(f"Score: {score:.4f}, Text: {text}")
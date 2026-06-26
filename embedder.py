from sentence_transformers import SentenceTransformer
# Lightweight and fast embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

def embed(texts):
    return model.encode(texts)
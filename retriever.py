import faiss
import numpy as np
from .embedder import embed
# Load medical knowledge base
with open("rag/knowledge_base.txt", "r") as f:
    documents = f.readlines()
# Create embeddings
doc_embeddings = embed(documents)
# Create FAISS index
dimension = len(doc_embeddings[0])
index = faiss.IndexFlatL2(dimension)
index.add(np.array(doc_embeddings))
def retrieve(query, k=2):
    query_embedding = embed([query])
    _, indices = index.search(np.array(query_embedding), k)
    return [documents[i] for i in indices[0]]
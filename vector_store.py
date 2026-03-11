import faiss
import numpy as np

index = None
documents = []

def store_embeddings(embeddings, chunks):

    global index
    global documents

    dim = len(embeddings[0])

    index = faiss.IndexFlatL2(dim)

    index.add(np.array(embeddings))

    documents.extend(chunks)


def search(query_embedding, top_k=3):

    D, I = index.search(query_embedding, top_k)

    results = [documents[i] for i in I[0]]

    return results
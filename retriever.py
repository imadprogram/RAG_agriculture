from embeddings import generate_embeddings
from vector_store import collection



def retrieve(question , top_k=3):
    query_embedding = generate_embeddings([question])
    
    results = collection.query(query_embeddings=query_embedding, n_results=top_k)

    return results


print(retrieve("What are the benefits of drip irrigation?"))
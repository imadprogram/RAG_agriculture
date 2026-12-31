from embeddings import generate_embeddings
from vector_store import collection
from chunker import all_chunks


ids = []
metadatas = []

texts = [chunk['text'] for chunk in all_chunks]
embeddings = generate_embeddings(texts)

for chunk in all_chunks:
    unique_id = f"{chunk['source']}_{chunk['page']}_{chunk['chunk_id']}"
    ids.append(unique_id)
    metadatas.append({"source":chunk['source'],"page":chunk['page'],"chunk_id":chunk['chunk_id']})
    
collection.upsert(ids=ids, metadatas=metadatas, embeddings=embeddings, documents=texts)
print(collection.count())
from sentence_transformers import SentenceTransformer
from chunker import all_chunks


model = SentenceTransformer("all-MiniLM-L6-v2")

texts = [chunk['text'] for chunk in all_chunks]

embeddings = model.encode(texts)

print(embeddings.shape)
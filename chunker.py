from pdf_loader import documents


all_chunks = []

def chunk_text(text, chunk_size=500, overlap=50):
    chunks = []
    start = 0

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")
    elif chunk_size <= overlap:
        raise ValueError("Overlap must be smaller than chunk size")
    elif overlap < 0:
        raise ValueError("Overlap cannot be negative")

    while start < len(text):
        end = chunk_size + start
        substring = text[start:end]
        chunks.append(substring)

        if end >= len(text):
            break

        start = end - overlap

    return chunks


for doc in documents:
    chunks = chunk_text(doc['text'])

    for index, chunk in enumerate(chunks):
        all_chunks.append({
            'text': chunk,
            'source': doc['source'],
            'page': doc['page'],
            'chunk_id': index
        })


print(all_chunks[0])
print(len(all_chunks))
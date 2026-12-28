import pymupdf
from pathlib import Path


path = Path("data/pdfs")

documents = []

for file in path.glob("*.pdf"):
    with pymupdf.open(file) as doc:
        for page in doc:
            documents.append({'text':page.get_text(), 'source':file.name, 'page':page.number+1})
    

import os
import fitz  # PyMuPDF
from vectorstore.chroma_db import ChromaDBStore

class DocumentIngestor:
    def __init__(self):
        self.store = ChromaDBStore()

    def chunk_text(self, text: str, chunk_size: int = 1000, overlap: int = 200) -> list[str]:
        words = text.split()
        chunks = []
        for i in range(0, len(words), chunk_size - overlap):
            chunk = " ".join(words[i:i + chunk_size])
            chunks.append(chunk)
        return chunks

    def ingest_pdf(self, file_path: str):
        doc = fitz.open(file_path)
        text = ""
        for page in doc:
            text += page.get_text()
        
        chunks = self.chunk_text(text)
        metadatas = [{"source": os.path.basename(file_path)} for _ in chunks]
        self.store.add_documents(chunks, metadatas)
        return len(chunks)

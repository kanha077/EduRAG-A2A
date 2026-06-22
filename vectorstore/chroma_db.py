import chromadb
from config.settings import settings
from vectorstore.embeddings import Embedder
import uuid

class ChromaDBStore:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=settings.CHROMA_DB_DIR)
        self.collection = self.client.get_or_create_collection(name="edurag_knowledge")
        self.embedder = Embedder()

    def add_documents(self, documents: list[str], metadatas: list[dict]):
        embeddings = self.embedder.embed_batch(documents)
        ids = [str(uuid.uuid4()) for _ in documents]
        self.collection.add(
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )

    def query(self, query_text: str, n_results: int = 3) -> dict:
        query_embedding = self.embedder.embed_text(query_text)
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        return results

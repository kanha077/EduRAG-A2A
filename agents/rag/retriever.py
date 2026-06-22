from vectorstore.chroma_db import ChromaDBStore

class Retriever:
    def __init__(self):
        self.store = ChromaDBStore()

    def retrieve(self, query: str, top_k: int = 3):
        results = self.store.query(query, n_results=top_k)
        documents = []
        sources = []
        if results and "documents" in results and results["documents"]:
            documents = results["documents"][0]
        if results and "metadatas" in results and results["metadatas"]:
            sources = [m.get("source", "Unknown") for m in results["metadatas"][0]]
        return documents, sources

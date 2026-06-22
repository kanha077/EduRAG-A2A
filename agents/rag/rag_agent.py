from agents.rag.retriever import Retriever
from agents.rag.generator import Generator

class RAGAgent:
    def __init__(self):
        self.retriever = Retriever()
        self.generator = Generator()

    async def process(self, input_data: dict) -> dict:
        query = input_data.get("query", "")
        
        # 1. Retrieve
        contexts, sources = self.retriever.retrieve(query)
        
        # 2. Generate
        answer = await self.generator.generate(query, contexts)
        
        return {
            "answer": answer,
            "chunks": contexts,
            "sources": sources
        }

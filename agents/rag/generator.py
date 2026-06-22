from llm.ollama_client import OllamaClient
from llm.prompt_loader import PromptLoader

class Generator:
    def __init__(self):
        self.llm = OllamaClient()
        self.system_prompt = PromptLoader.load_prompt("rag")

    async def generate(self, query: str, contexts: list[str]) -> str:
        context_str = "\n\n".join([f"Context {i+1}: {c}" for i, c in enumerate(contexts)])
        prompt = f"Context:\n{context_str}\n\nQuery: {query}"
        return await self.llm.generate(prompt, self.system_prompt)

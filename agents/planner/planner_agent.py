from llm.ollama_client import OllamaClient
from llm.prompt_loader import PromptLoader
import json

class PlannerAgent:
    def __init__(self):
        self.llm = OllamaClient()
        self.system_prompt = PromptLoader.load_prompt("planner")

    async def process(self, input_data: dict) -> dict:
        query = input_data.get("query", "")
        response = await self.llm.generate_json(query, self.system_prompt)
        
        # Provide fallback if LLM doesn't return correct schema
        if not isinstance(response, dict):
            response = {}
        
        return {
            "retrieve": response.get("retrieve", True),
            "verify": response.get("verify", True),
            "teach": response.get("teach", True),
            "quiz": response.get("quiz", True)
        }

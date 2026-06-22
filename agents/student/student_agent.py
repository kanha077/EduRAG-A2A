from llm.ollama_client import OllamaClient
from llm.prompt_loader import PromptLoader

class StudentAgent:
    def __init__(self):
        self.llm = OllamaClient()
        self.system_prompt = PromptLoader.load_prompt("student")

    async def process(self, input_data: dict) -> dict:
        text = input_data.get("text", "")
        
        prompt = f"Read this text and act as a student:\n{text}"
        response = await self.llm.generate_json(prompt, self.system_prompt)
        
        return {
            "confusions": response.get("confusions", []),
            "questions": response.get("questions", [])
        }

from llm.ollama_client import OllamaClient
from llm.prompt_loader import PromptLoader

class QuizAgent:
    def __init__(self):
        self.llm = OllamaClient()
        self.system_prompt = PromptLoader.load_prompt("quiz")

    async def process(self, input_data: dict) -> dict:
        text = input_data.get("text", "")
        topic = input_data.get("topic", "Unknown")
        prompt = f"Topic: {topic}\nGenerate at least 3 multiple choice questions and 1 exercise for this text:\n{text}"
        response = await self.llm.generate_json(prompt, self.system_prompt)
        
        return {
            "mcqs": response.get("mcqs", []),
            "exercises": response.get("exercises", [])
        }

from llm.ollama_client import OllamaClient
from llm.prompt_loader import PromptLoader
import json

class TeacherAgent:
    def __init__(self):
        self.llm = OllamaClient()
        self.system_prompt = PromptLoader.load_prompt("teacher")

    async def process(self, input_data: dict) -> dict:
        text = input_data.get("text", "")
        difficulty = input_data.get("difficulty", "UG")
        refine = input_data.get("refine", False)
        feedback = input_data.get("feedback", {})

        topic = input_data.get("topic", "Unknown Topic")
        prompt = f"Topic to teach: {topic}\nSource Text: {text}\nTarget Audience: {difficulty}\n"
        if refine:
            prompt += f"\nStudent Feedback:\n{json.dumps(feedback)}\nRefine the explanation based on this feedback."

        response = await self.llm.generate_json(prompt, self.system_prompt)
        
        return {
            "explanation": response.get("explanation", text),
            "examples": response.get("examples", []),
            "analogy": response.get("analogy", ""),
            "visual_understanding": response.get("visual_understanding", ""),
            "common_mistakes": response.get("common_mistakes", [])
        }

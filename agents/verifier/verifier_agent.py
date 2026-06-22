from llm.ollama_client import OllamaClient
from llm.prompt_loader import PromptLoader

class VerifierAgent:
    def __init__(self):
        self.llm = OllamaClient()
        self.system_prompt = PromptLoader.load_prompt("verifier")

    async def process(self, input_data: dict) -> dict:
        text = input_data.get("text", "")
        
        # Prompt LLM to verify text
        response = await self.llm.generate_json(f"Verify this text: {text}", self.system_prompt)
        
        score = response.get("score", 100)
        issues = response.get("issues", [])
        verified_text = response.get("verified_text", text)

        return {
            "score": score,
            "issues": issues,
            "verified_text": verified_text
        }

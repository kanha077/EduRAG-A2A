import httpx
from config.settings import settings
import json

class OllamaClient:
    def __init__(self):
        self.base_url = settings.OLLAMA_BASE_URL
        self.model = settings.MODEL_NAME

    async def generate(self, prompt: str, system: str = "") -> str:
        async with httpx.AsyncClient() as client:
            payload = {
                "model": self.model,
                "prompt": prompt,
                "system": system,
                "stream": False
            }
            response = await client.post(f"{self.base_url}/api/generate", json=payload, timeout=120.0)
            response.raise_for_status()
            return response.json().get("response", "")

    async def generate_json(self, prompt: str, system: str = "") -> dict:
        async with httpx.AsyncClient() as client:
            payload = {
                "model": self.model,
                "prompt": prompt,
                "system": system,
                "stream": False,
                "format": "json"
            }
            response = await client.post(f"{self.base_url}/api/generate", json=payload, timeout=120.0)
            response.raise_for_status()
            text = response.json().get("response", "{}")
            try:
                return json.loads(text)
            except json.JSONDecodeError:
                return {}

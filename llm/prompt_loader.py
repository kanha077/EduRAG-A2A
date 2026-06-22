import os

class PromptLoader:
    @staticmethod
    def load_prompt(agent_name: str) -> str:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        prompt_path = os.path.join(base_dir, "agents", agent_name, "prompt.txt")
        try:
            with open(prompt_path, "r", encoding="utf-8") as f:
                return f.read()
        except FileNotFoundError:
            return f"You are the {agent_name} agent."

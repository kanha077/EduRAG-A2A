]from typing import List
from schemas.message import Message

class HistoryStore:
    def __init__(self):
        self.history: List[Message] = []

    def add_message(self, message: Message):
        self.history.append(message)

    def get_history(self) -> List[Message]:
        return self.history

    def get_context_string(self) -> str:
        return "\n".join([f"{m.sender}: {m.content}" for m in self.history])

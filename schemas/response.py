from pydantic import BaseModel
from typing import List, Optional

class ComposerResponse(BaseModel):
    topic: str
    difficulty: str
    confidence_score: float
    explanation: str
    examples: List[str] = []
    analogy: str = ""
    visual_understanding: str = ""
    common_mistakes: List[str] = []
    exercises: List[str] = []
    quiz: List[dict] = []
    references: List[str] = []
    sources: List[str] = []

class RAGResponse(BaseModel):
    answer: str
    chunks: List[str] = []
    sources: List[str] = []

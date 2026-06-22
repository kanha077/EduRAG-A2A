from pydantic import BaseModel
from typing import List

class VerificationResult(BaseModel):
    score: float
    issues: List[str] = []
    verified_text: str

class StudentFeedback(BaseModel):
    confusions: List[str] = []
    questions: List[str] = []

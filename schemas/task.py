from pydantic import BaseModel

class TaskDecomposition(BaseModel):
    retrieve: bool = True
    verify: bool = True
    teach: bool = True
    quiz: bool = True

class StudentQuery(BaseModel):
    query: str
    difficulty: str = "UG"

from schemas.response import ComposerResponse

class ComposerAgent:
    def __init__(self):
        pass

    async def process(self, input_data: dict) -> dict:
        teacher = input_data.get("teacher", {})
        verifier = input_data.get("verifier", {})
        quiz = input_data.get("quiz", {})
        rag = input_data.get("rag", {})

        response = ComposerResponse(
            topic=input_data.get("topic", "Unknown Topic"),
            difficulty=input_data.get("difficulty", "UG"),
            confidence_score=verifier.get("score", 0.0),
            explanation=teacher.get("explanation", ""),
            examples=teacher.get("examples", []),
            analogy=teacher.get("analogy", ""),
            visual_understanding=teacher.get("visual_understanding", ""),
            common_mistakes=teacher.get("common_mistakes", []),
            exercises=quiz.get("exercises", []),
            quiz=quiz.get("mcqs", []),
            references=rag.get("sources", []),
            sources=rag.get("sources", [])
        )
        
        return response.dict()

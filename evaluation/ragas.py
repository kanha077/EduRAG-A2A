# Placeholder for future RAGAS integration
class RagasEvaluator:
    def evaluate(self, question: str, answer: str, contexts: list[str]) -> dict:
        return {
            "faithfulness": 0.9,
            "answer_relevancy": 0.85,
            "context_precision": 0.8
        }

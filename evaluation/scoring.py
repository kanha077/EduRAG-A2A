class VerificationScorer:
    @staticmethod
    def score(text: str) -> float:
        # Simple heuristic scoring
        score = 100.0
        if "hallucination" in text.lower():
            score -= 20
        return score

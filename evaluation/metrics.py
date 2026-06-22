def calculate_hallucination_score(original: str, generated: str) -> float:
    # Dummy implementation for now
    # A real implementation would use LLM as judge or RAGAS
    return 0.1 # Low hallucination

def calculate_coverage_score(required_topics: list[str], generated: str) -> float:
    if not required_topics:
        return 1.0
    covered = sum(1 for topic in required_topics if topic.lower() in generated.lower())
    return covered / len(required_topics)

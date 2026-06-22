class ProgressStore:
    def __init__(self):
        self.progress = {}

    def record_progress(self, student_id: str, topic: str, score: float):
        if student_id not in self.progress:
            self.progress[student_id] = {}
        self.progress[student_id][topic] = score

    def get_progress(self, student_id: str) -> dict:
        return self.progress.get(student_id, {})

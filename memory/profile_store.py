class ProfileStore:
    def __init__(self):
        self.profiles = {}

    def get_profile(self, student_id: str) -> dict:
        return self.profiles.get(student_id, {"difficulty": "UG", "interests": []})

    def update_profile(self, student_id: str, profile_data: dict):
        if student_id not in self.profiles:
            self.profiles[student_id] = {}
        self.profiles[student_id].update(profile_data)

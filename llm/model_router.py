from config.settings import settings

class ModelRouter:
    @staticmethod
    def get_model_for_task(task_type: str) -> str:
        # Currently defaults to qwen2.5-coder:7b for all tasks.
        # Future enhancement: route to specialized models based on task
        return settings.MODEL_NAME

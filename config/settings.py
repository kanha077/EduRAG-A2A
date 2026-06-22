from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    MODEL_NAME: str = "qwen2.5-coder:7b"
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"
    CHROMA_DB_DIR: str = "./chroma_data"
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"

settings = Settings()

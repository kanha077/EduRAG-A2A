from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from config.settings import settings
from config.logging import logger
from api.server import router as api_router

app = FastAPI(
    title="EduRAG-A2A",
    description="Agent-to-Agent educational RAG system",
    version="0.1.0"
)

app.include_router(api_router)

app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")

@app.on_event("startup")
async def startup_event():
    logger.info(f"Starting EduRAG-A2A with model {settings.MODEL_NAME}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

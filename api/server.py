from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os
import shutil
from vectorstore.ingestion import DocumentIngestor
from schemas.task import StudentQuery
from orchestrator.orchestrator import orchestrator_instance
from agents.planner.planner_agent import PlannerAgent
from agents.rag.rag_agent import RAGAgent
from agents.verifier.verifier_agent import VerifierAgent
from agents.teacher.teacher_agent import TeacherAgent
from agents.student.student_agent import StudentAgent
from agents.quiz.quiz_agent import QuizAgent
from agents.composer.composer_agent import ComposerAgent

router = APIRouter(prefix="/api/v1")

# Register agents on load
orchestrator_instance.register_agents({
    "planner": PlannerAgent(),
    "rag": RAGAgent(),
    "verifier": VerifierAgent(),
    "teacher": TeacherAgent(),
    "student": StudentAgent(),
    "quiz": QuizAgent(),
    "composer": ComposerAgent()
})

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")
    
    # Save the file
    pdf_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "knowledge", "pdfs")
    os.makedirs(pdf_dir, exist_ok=True)
    file_path = os.path.join(pdf_dir, file.filename)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # Ingest the file
    try:
        ingestor = DocumentIngestor()
        chunks = ingestor.ingest_pdf(file_path)
        return {"status": "success", "message": f"Successfully ingested {file.filename} into {chunks} chunks"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to ingest document: {str(e)}")

@router.post("/transcribe")
async def transcribe_audio(audio: UploadFile = File(...)):
    import httpx
    async with httpx.AsyncClient() as client:
        files = {"audio": (audio.filename, audio.file, audio.content_type)}
        data = {"prompt": "Transcribe this audio exactly word for word."}
        try:
            response = await client.post(
                "https://kanha077-apibuildconnection.hf.space/api/process", 
                data=data, 
                files=files, 
                timeout=60.0
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"ASR API Error: {str(e)}")

@router.post("/query")
async def process_query(query: StudentQuery):
    try:
        result = await orchestrator_instance.process_query(query)
        return {"status": "success", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/health")
def health_check():
    return {"status": "ok"}

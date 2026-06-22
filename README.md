# EduRAG-A2A

**EduRAG-A2A** is an advanced, hallucination-resistant, pedagogically optimized educational content generation system. Instead of simply acting as a standard Q&A bot, it simulates an **Agent-to-Agent (A2A)** educational workflow using specialized AI agents collaborating together to deliver a rich, tailored learning experience.

---

## 🌟 Key Features

- **Agentic Workflow Engine:** A multi-step pipeline where different LLM personas collaborate, verify, critique, and refine educational content.
- **Interactive PDF Ingestion:** Seamlessly upload textbooks or documents. The system parses, chunks, and vectorizes them using local embeddings for fast Retrieval-Augmented Generation (RAG).
- **Audio/Speech-to-Text Integration:** Speak your questions using the built-in microphone feature powered by an external ASR model, proxied securely through the backend.
- **Adaptive Difficulty:** Tailors explanations to specific target audiences (e.g., High School, Undergrad, Interview Prep).
- **Rich Educational Output:** Every response automatically generates:
  - Clear explanations adapted to the target level
  - Real-world examples
  - Intuitive analogies
  - Visual intuition descriptions
  - Common mistakes to avoid
  - Interactive Multiple-Choice Questions (MCQs) to test understanding
- **Self-Critique & Refinement:** Includes a simulated "Student Agent" that predicts where a real student might get confused, allowing the "Teacher Agent" to refine its explanation before showing it to you.
- **Fully Local & Private:** Runs entirely locally using Ollama, ChromaDB, and Sentence-Transformers.

---

## 🧠 The Agent Architecture

When you ask a question, the request travels through a sophisticated pipeline:

1. **Planner Agent:** Analyzes your query and decides the necessary steps (e.g., Do we need to retrieve from the PDF? Do we need to generate a quiz?).
2. **RAG Agent:** Retrieves the most relevant context from your uploaded PDF using ChromaDB and drafts an initial factual answer.
3. **Verifier Agent:** Fact-checks the RAG output, detecting and mitigating potential hallucinations.
4. **Teacher Agent (Draft):** Transforms the verified facts into an engaging lesson tailored to your selected difficulty level, complete with analogies and examples.
5. **Student Simulator Agent:** Reads the draft lesson and provides feedback, highlighting areas that might be confusing or underspecified.
6. **Teacher Agent (Final):** Refines and polishes the explanation based on the simulated student's feedback.
7. **Quiz Agent:** Generates relevant MCQs based on the final lesson.
8. **Composer Agent:** Formats the final package and sends it to the beautifully crafted dark-mode frontend.

---

## 🛠️ Tech Stack

- **Backend:** Python, FastAPI, Uvicorn
- **Local LLMs:** [Ollama](https://ollama.com/) (Default: `qwen2.5-coder:7b`)
- **Embeddings:** `sentence-transformers` (`all-MiniLM-L6-v2`)
- **Vector Database:** ChromaDB (Persistent local storage)
- **Document Parsing:** PyMuPDF (`fitz`)
- **Frontend:** Vanilla HTML, CSS, JavaScript (Responsive Dark Mode)
- **Speech Recognition:** HuggingFace ASR Space via Backend Proxy

---

## 🚀 Getting Started

### Prerequisites
1. **Python 3.9+** installed.
2. **Ollama** installed and running on your machine.
3. Pull the required model via Ollama:
   ```bash
   ollama pull qwen2.5-coder:7b
   ```

### Installation

1. **Clone the repository and navigate to the project directory:**
   ```bash
   cd EduRAG-A2A
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv myvnv
   myvnv\Scripts\activate  # Windows
   # source myvnv/bin/activate  # Mac/Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables:**
   Create a `.env` file in the root directory if you need to override defaults:
   ```env
   MODEL_NAME=qwen2.5-coder:7b
   OLLAMA_BASE_URL=http://localhost:11434
   CHROMA_DB_DIR=./chroma_data
   ```

### Running the Application

1. **Start the FastAPI server:**
   ```bash
   uvicorn main:app --reload
   ```
2. **Open your browser:**
   Navigate to `http://localhost:8000` to interact with the UI.
3. **Upload a PDF** using the drag-and-drop zone.
4. **Ask questions** by typing or using the microphone button!

---

## 🤝 Project Structure

```text
EduRAG-A2A/
├── agents/                 # Logic and prompts for all AI personas
│   ├── planner/
│   ├── rag/
│   ├── verifier/
│   ├── teacher/
│   ├── student/
│   ├── quiz/
│   └── composer/
├── api/                    # FastAPI routers and endpoints
├── config/                 # Environment settings and logging
├── frontend/               # UI HTML, CSS, and JS
├── llm/                    # Ollama client and prompt loaders
├── memory/                 # Short/long-term memory stores
├── orchestrator/           # The central A2A pipeline logic
├── schemas/                # Pydantic data models
├── vectorstore/            # ChromaDB and Embedding integrations
├── main.py                 # FastAPI application entry point
└── requirements.txt        # Project dependencies
```

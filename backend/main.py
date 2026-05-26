

from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware

from backend.database import Base, engine
from backend.resume_parser import extract_text_from_pdf
from backend.rag import create_vector_store, retrieve_context
from backend.interview_flow import start_interview, get_next_question

import shutil
import os

app = FastAPI()

# =========================
# CORS
# =========================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# DATABASE
# =========================
Base.metadata.create_all(bind=engine)

# =========================
# UPLOAD FOLDER
# =========================
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# =========================
# HOME ROUTE
# =========================
@app.get("/")
def home():
    return {"message": "AI Interview System Backend Running"}


# =========================
# UPLOAD + START INTERVIEW
# =========================
@app.post("/upload")
async def upload_resume(
    role: str = Form(...),
    file: UploadFile = File(...)
):
    try:

        # Save uploaded resume
        file_path = os.path.join(UPLOAD_FOLDER, file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Extract resume text
        resume_text = extract_text_from_pdf(file_path)

        if not resume_text or len(resume_text.strip()) == 0:
            return {
                "success": False,
                "error": "Could not extract text from PDF"
            }

        # Create vector database
        vectordb = create_vector_store(resume_text)

        # Retrieve RAG context
        context = retrieve_context(
            vectordb,
            f"{role} skills projects experience technologies"
        )

        # Start interview session
        session = start_interview(
            role,
            resume_text,
            context
        )

        return {
            "success": True,
            "session_id": session["session_id"],
            "question": session["question"],
            "progress": session["progress"]
        }

    except Exception as e:
        print("UPLOAD ERROR:", str(e))

        return {
            "success": False,
            "error": str(e)
        }


# =========================
# NEXT QUESTION FLOW
# =========================
@app.post("/next")
def next_question(
    session_id: str = Form(...),
    answer: str = Form(...)
):
    try:

        result = get_next_question(
            session_id,
            answer
        )

        return result

    except Exception as e:
        print("NEXT QUESTION ERROR:", str(e))

        return {
            "success": False,
            "error": str(e)
        }


# =========================
# SAVE ANSWER
# =========================
@app.post("/answer")
def submit_answer(
    role: str = Form(...),
    question: str = Form(...),
    answer: str = Form(...)
):
    try:

        # Optional API
        # currently interview flow handled by /next

        return {
            "success": True,
            "message": "Answer received"
        }

    except Exception as e:
        print("ANSWER ERROR:", str(e))

        return {
            "success": False,
            "error": str(e)
        }
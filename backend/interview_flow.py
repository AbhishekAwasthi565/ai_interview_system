


import uuid
from datetime import datetime
from backend.question_generator import generate_questions

INTERVIEW_SESSIONS = {}


def start_interview(role: str, resume_text: str, context: str):
    session_id = str(uuid.uuid4())

    questions = generate_questions(role, resume_text, context)

    if not questions:
        questions = [
            "Tell me about yourself",
            "Explain your strongest project",
            "What technologies did you use?",
            "What challenges did you face?",
            "Why should we hire you?"
        ]

    INTERVIEW_SESSIONS[session_id] = {
        "role": role,
        "resume_text": resume_text,
        "context": context,
        "questions": questions,
        "current_index": 0,
        "answers": [],
        "created_at": datetime.now()
    }

    return {
        "session_id": session_id,
        "question": questions[0],
        "progress": f"1/{len(questions)}"
    }


def get_next_question(session_id: str, answer: str = None):
    session = INTERVIEW_SESSIONS.get(session_id)

    if not session:
        return {"success": False, "error": "Invalid session_id"}

    if answer:
        session["answers"].append(answer)

    session["current_index"] += 1

    if session["current_index"] >= len(session["questions"]):
        return {
            "completed": True,
            "message": "Interview completed",
            "answers": session["answers"]
        }

    return {
        "completed": False,
        "question": session["questions"][session["current_index"]],
        "progress": f"{session['current_index']+1}/{len(session['questions'])}"
    }
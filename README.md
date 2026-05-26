# 🧠 AI Interview System (React + FastAPI + Groq LLM)

An intelligent AI-powered interview platform that generates technical interview questions based on:
- Candidate Resume
- Role
- Context

It uses **LLMs (Groq / LLaMA)** and supports optional fallback models.

---

# 🚀 Features

- 📄 Resume-based question generation
- 🤖 AI interviewer (strict technical mode)
- ⚡ Fast response using Groq (LLaMA 3)
- 🧩 Clean React frontend
- 🔥 FastAPI backend
- 📦 Modular architecture
- 🛡️ Secure environment variable handling
- 🔁 Extensible to Gemini / HuggingFace fallback

---

# 🏗️ System Architecture

```

Frontend (React)
│
│ HTTP Requests
▼
FastAPI Backend (Python)
│
│ AI Request Handler
▼
Groq API (LLaMA 3.3)
│
▼
Generated Interview Questions
│
▼
Frontend UI Display

````

---

# 🧠 Key Design Decisions

## 1. LLM Choice (Groq over Gemini)
- Gemini caused:
  - ❌ model not found errors
  - ❌ quota limit (limit: 0)
- Groq chosen because:
  - ⚡ ultra-low latency
  - 💸 generous free tier
  - 🧠 strong LLaMA models

---

## 2. Model Strategy
We use:

- Primary: `llama-3.3-70b-versatile`
- Optional fallback:
  - HuggingFace models (offline/local)
  - Gemini (if quota available later)

---

## 3. Backend Design (FastAPI)
- REST API architecture
- Stateless request processing
- AI generation separated into service layer

---

## 4. Frontend Design (React)
- Simple UI for:
  - Upload resume
  - Select role
  - View AI questions
- API-driven architecture

---

## 5. Security Decisions
- API keys stored in `.env`
- No secrets inside frontend
- `.gitignore` protects:
  - venv/
  - node_modules/
  - .env

---

# 📁 Project Structure

```

ai\_interview\_system/
│
├── backend/
│   ├── main.py
│   ├── question\_generator.py
│   ├── requirements.txt
│   ├── .env
│   ├── venv/ ❌ (ignored)
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   ├── node\_modules/ ❌ (ignored)
│
├── .gitignore
└── README.md

````

---

# ⚙️ Backend Setup (FastAPI)

## 1. Create Virtual Environment

```bash
cd backend
python -m venv venv
venv\Scripts\activate
```

---

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3. Create `.env`

```env
GROQ_API_KEY=your_groq_api_key_here
```

---

## 4. Run Backend

```bash
uvicorn main:app --reload
```

Backend runs at:

```
http://127.0.0.1:8000
```

---

# 💻 Frontend Setup (React)

## 1. Install dependencies

```bash
cd frontend
npm install
```

---

## 2. Run React app

```bash
npm run dev
```

Frontend runs at:

```
http://localhost:5173
```

---

# 🤖 AI Model Integration

## Groq LLM Usage

```python
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": "You are a strict technical interviewer."},
        {"role": "user", "content": prompt}
    ]
)
```

---

# ⚠️ Known Issues & Fixes

## ❌ Gemini Errors (Previously Encountered)

* 404 model not found
* quota limit = 0
* API v1beta mismatch

### ✔ Solution:

Switched to Groq API.

---

## ❌ Git Push Issue (HTTP 408)

Cause:

* venv accidentally committed (267MB+)

### ✔ Fix:

```bash
git rm -r --cached venv
git commit -m "remove venv"
```

---

## ❌ PowerShell venv activation issue

Fixed using:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

---



# 👨‍💻 Author

Abhishek Awasthi

AI/ML + Backend Developer

---

# ⭐ Acknowledgements

* Groq API (LLaMA models)
* FastAPI
* React
* HuggingFace Transformers

---



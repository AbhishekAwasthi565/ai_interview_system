



# from groq import Groq
# import re

# client = Groq(api_key="")
from groq import Groq
from dotenv import load_dotenv
import os
import re

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_questions(role, resume, context):

    prompt = f"""
You are a strict technical interviewer.

Role: {role}

Resume:
{resume}

Context:
{context}

Generate 5 deep technical interview questions.
Return only numbered list.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a strict technical interviewer."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    text = response.choices[0].message.content or ""

    questions = re.split(r"\n\d+[\.\)]\s*", "\n" + text)
    questions = [q.strip() for q in questions if len(q.strip()) > 10]

    return questions[:5] if len(questions) >= 5 else [
        "Explain your project",
        "What tech stack did you use?",
        "Challenges you faced?",
        "System design?",
        "Why this approach?"
    ]


from backend.models import Interview

def save_interview(db, role, question, answer):
    try:
        data = Interview(
            role=role,
            question=question,
            answer=answer
        )

        db.add(data)
        db.commit()
        db.refresh(data)

        return data

    except Exception as e:
        db.rollback()
        raise e
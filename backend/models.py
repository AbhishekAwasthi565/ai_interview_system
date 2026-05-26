


from sqlalchemy import Column, Integer, String, Text
from backend.database import Base

class Interview(Base):
    __tablename__ = "interviews"

    id = Column(Integer, primary_key=True, index=True)
    role = Column(String(100))
    question = Column(Text)
    answer = Column(Text)
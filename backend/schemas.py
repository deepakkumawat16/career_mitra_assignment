from pydantic import BaseModel
from typing import Optional

class StudentBase(BaseModel):
    name: str
    student_class: str
    interests: str
    aptitude_score: float

class StudentCreate(StudentBase):
    pass

class StudentResponse(StudentBase):
    id: int
    
    class Config:
        from_attributes = True

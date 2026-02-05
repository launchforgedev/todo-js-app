from pydantic import BaseModel

class TaskCreate(BaseModel):
    title: str

class TaskOut(TaskCreate):
    id: int
    completed: bool

    class Config:
        from_attributes = True
from pydantic import BaseModel

class ToDoItem(BaseModel):
    id: int
    title: str
    description: str
    completed: bool = False
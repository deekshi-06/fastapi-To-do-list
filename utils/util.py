from pydantic import BaseModel

class ToDoItem(BaseModel):
    id: int
    title: str
    description: str
    completed: bool = False

todos = []

def create_todo(item: ToDoItem):
    todos.append(item)
    return {"message": "To-Do item created", "item": item}

def get_todo(title: str):
    for todo in todos:
        if todo.title == title:
            return {"todo": todo}

def update_todo(id: int, item: ToDoItem):
    for index, todo in enumerate(todos):
        if todo.id == id:
            todos[index] = item
            return {"message": f"To-Do item with id {id} updated", "item": item}

def delete_todo(title: str):
    for index, todo in enumerate(todos):
        if todo.title == title:
            deleted = todos.pop(index)
            return {"message": f"To-Do with title {title} deleted", "item": deleted}

'''A simple to-do list application using FastAPI'''

from fastapi import FastAPI
from utils.util import create_todo,get_todo,update_todo, delete_todo
from schema.tables import ToDoItem

app = FastAPI()

@app.post("/create-item")
def read_item(user: ToDoItem):
    ''' function that creates a to-do item '''
    return create_todo(user)

@app.get("/get-item")
def read_item(title: str):
    ''' function that fetches a to-do item by title '''
    return get_todo(title)

@app.put("/update-item")
def update_item(id: int, item: ToDoItem):
    '''function that updates a to-do item by id'''
    return update_todo(id, item)

@app.delete("/delete-item")
def delete_item(title: str):
    '''function that deletes a to-do item by title'''
    return delete_todo(title)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
            "main:app",
            host="0.0.0.0",
            port=8001,
            reload=True
        )
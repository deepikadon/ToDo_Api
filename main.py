from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

# Fake Database
todos = []
todo_id_counter = 1


# Pydantic Model
class Todo(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False


# Home Route
@app.get("/")
def read_root():
    return {"message": "Welcome to TODO API"}


# Create Todo
@app.post("/todos")
def create_todo(todo: Todo):

    global todo_id_counter

    new_todo = {
        "id": todo_id_counter,
        "title": todo.title,
        "description": todo.description,
        "completed": todo.completed
    }

    todos.append(new_todo)
    todo_id_counter += 1

    return {
        "message": "Todo created successfully",
        "todo": new_todo
    }


# Get Todo By ID
@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):

    for todo in todos:
        if todo["id"] == todo_id:
            return todo

    raise HTTPException(status_code=404, detail="Todo not found")


# Get All Todos With Filters
@app.get("/todos")
def get_all_todos(
    completed: Optional[bool] = Query(None),
    title: Optional[str] = Query(None)
):

    filtered_todos = todos

    # Filter by completed
    if completed is not None:
        filtered_todos = [
            todo for todo in filtered_todos
            if todo["completed"] == completed
        ]

    # Filter by title
    if title:
        filtered_todos = [
            todo for todo in filtered_todos
            if title.lower() in todo["title"].lower()
        ]

    return filtered_todos


# Update Todo
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: Todo):

    for todo in todos:

        if todo["id"] == todo_id:

            todo["title"] = updated_todo.title
            todo["description"] = updated_todo.description
            todo["completed"] = updated_todo.completed

            return {
                "message": "Todo updated successfully",
                "todo": todo
            }

    raise HTTPException(status_code=404, detail="Todo not found")


# Delete Todo
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):

    for index, todo in enumerate(todos):

        if todo["id"] == todo_id:

            deleted_todo = todos.pop(index)

            return {
                "message": "Todo deleted successfully",
                "todo": deleted_todo
            }

    raise HTTPException(status_code=404, detail="Todo not found")
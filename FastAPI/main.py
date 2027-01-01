from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todos = []

class Todo(BaseModel):
  id:int
  title:str
  status:bool = False
  
@app.post("/todo")
def create_todo(todo:Todo):
  todos.append(todo)
  return {
    "message": "Todo is created",
    "data": todo
  }
    
@app.get("/todo")
def get_todos():
  return todos
  
@app.get("/todo/{todo_ID}")
def get_todo(todo_ID:int):
  for todo in todos:
    if todo.id == todo_ID:
      return todo
  return('Todo is Not Found')  
  
@app.put("/todo/{todo_ID}")
def update_todo(todo_ID:int,updated_todo:Todo):
    for index,todo in enumerate(todos):
      if todo.id == todo_ID:
        todos[index] = updated_todo
        return {
          "message": "Todo Is Updated",
          "data": updated_todo
        }
    return {'message': 'Todo is not found'}
  
@app.delete("/todo/{todo_ID}")
def delete_todo(todo_ID:int):
  for index,todo in enumerate(todos):
    if todo.id == todo_ID:
      todos.pop(index)
      return{'message':"Todo is Deleted"}
  return{"error":"Todo is not Found"}
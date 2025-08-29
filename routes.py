from fastapi import APIRouter
from models import Todo
import crud

router = APIRouter()

@router.get("/")
def get_data():
    return crud.get_data()

@router.post("/addToDo")
def add_ToDo(todo:Todo):
    return crud.add_todo(todo)

@router.get("/tasks/{Id}")
def get_single(Id:int):
    return crud.get_single(Id)

@router.put("/tasks/edit/{Id}")
def edit(Id:int, new_todo:Todo):
    return crud.edit(Id, new_todo)

@router.delete("/tasks/delete/{Id}")
def delete(Id:int):
    return crud.delete(Id)
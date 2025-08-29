from models import Todo
from database import tododata

def get_data():
    return tododata

def add_todo(todo:Todo):
    todo.Id = len(tododata) + 1
    tododata.append(todo)
    return "success"

def get_single(Id:int):
    for todo in tododata:
        if todo.Id == Id:
            return todo
    return "not exist"

def edit(Id:int , new_todo:Todo):
    for todo in tododata:
        if todo.Id == Id:
            todo.task = new_todo.task
            todo.priority = new_todo.priority
            return "success"
    return "not found"

def delete(Id:int):
    for index, todo in enumerate(tododata):
        if todo.Id == Id:
            tododata.pop(index)
            return "success"
    return "not found"

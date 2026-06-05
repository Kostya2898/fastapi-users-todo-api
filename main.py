from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, field_validator

app = FastAPI()

users = []
tasks = []


class User(BaseModel):
    username: str
    email: EmailStr

    @field_validator("username")
    @classmethod
    def no_spaces(cls, v: str) -> str:
        if " " in v:
            raise ValueError("Username не повинен містити пробілів")
        return v


@app.post("/users/")
def create_user(user: User):
    for u in users:
        if u["username"] == user.username:
            raise HTTPException(status_code=400, detail="User already exists")
    users.append(user.dict())
    return {"status": "user added"}


@app.get("/users/")
def get_users():
    return {"users": users}


class Task(BaseModel):
    name: str
    description: str


@app.get("/tasks/")
def get_tasks():
    return tasks


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    if task_id < 0 or task_id >= len(tasks):
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks[task_id]


@app.post("/tasks/")
def create_task(task: Task):
    tasks.append(task.dict())
    return {"status": "Task added"}


@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):
    if task_id < 0 or task_id >= len(tasks):
        raise HTTPException(status_code=404, detail="Task not found")
    tasks[task_id] = updated_task.dict()
    return {"status": "Task updated"}


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if task_id < 0 or task_id >= len(tasks):
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks[task_id]
    return {"status": "Task deleted"}
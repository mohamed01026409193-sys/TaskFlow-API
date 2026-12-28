from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel

app = FastAPI()

# users for testing
users = {
    "admin@test.com": {"password": "123456", "role": "admin"},
    "user@test.com": {"password": "123456", "role": "user"},
}

tasks = []
next_id = 1

oauth2 = OAuth2PasswordBearer(tokenUrl="login")

class TaskIn(BaseModel):
    title: str
    description: str = ""
    status: str = "todo"

def get_user(token: str = Depends(oauth2)):
    if token not in users:
        raise HTTPException(status_code=401, detail="not authorized")
    return {"email": token, "role": users[token]["role"]}

@app.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends()):
    u = users.get(form.username)
    if not u or u["password"] != form.password:
        raise HTTPException(status_code=401, detail="wrong email or password")
    return {"access_token": form.username, "role": u["role"]}

@app.post("/tasks")
def add_task(task: TaskIn, user=Depends(get_user)):
    global next_id
    new_task = {"id": next_id, "title": task.title, "description": task.description, "status": task.status, "owner": user["email"]}
    tasks.append(new_task)
    next_id += 1
    return new_task

@app.get("/tasks")
def get_tasks(user=Depends(get_user)):
    if user["role"] == "admin":
        return tasks
    result = []
    for t in tasks:
        if t["owner"] == user["email"]:
            result.append(t)
    return result

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, user=Depends(get_user)):
    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="only admin can delete")
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return {"message": "deleted"}
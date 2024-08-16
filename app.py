import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
from db import Database

from models.task import Task
from models.UserRegister import NewUser
from models.NewPost import NewPost
from models.DelUser import DelUser
from models.EditUser import EditUser

app = FastAPI()

db = Database()


@app.get("/")
async def get_version():
    return {"version": "0.1.0"}


@app.post("/task")
async def create_task(task: Task):
    db.create_task(task)
    return {"message": "Task created successfully"}

@app.post("/register")
async def register_user(user: NewUser):
    db.register_user(user)
    return {"message": "User registered successfully"}

@app.post("/create_post")
async def create_post(post: NewPost):
        db.create_post(post)
        return {"message": "Post created successfully"}

@app.post("/removeUser")
async def deleteUser(DelUser: DelUser):
        db.deleteUser(DelUser)
        return {"message": "User has been deleted"}

@app.post("/edituser")
async def edituser(EditUser: EditUser):
        db.edituser(EditUser)
        return {"message": "Information edited successfully"}
    


if __name__ == "__main__":
    uvicorn.run(app, port=8000, host="0.0.0.0")

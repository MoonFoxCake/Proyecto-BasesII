import uvicorn
from fastapi import FastAPI
from db import Database

from models.NewPost import NewPost
from models.user import NewUser, DelUser, EditUser

app = FastAPI()
db = Database()

@app.get("/")
async def get_version():
    return {"message": "Connection acknowledge"}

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

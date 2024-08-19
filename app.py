from fastapi import FastAPI, status, Response
from db import Database, ResultCode
from models.NewPost import NewPost
from models.user import NewUser, DelUser, EditUser
from typing import Optional
from typing import Optional
import uvicorn


app = FastAPI()
db = Database()


@app.get("/")
async def get_version():
    return {"message": "Connection acknowledge"}


@app.post("/registerUser")
async def register_user(user: NewUser, response: Response):
    request = db.register_user(user)
    match request:
        case ResultCode.SUCCESS:
            return {"message": "User created successfully"}
        case ResultCode.FAILED_TRANSACTION:
            response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
            return {"message": "An internal error ocurred"}
        case ResultCode.REPEATED_ELEMENT:
            response.status_code = status.HTTP_409_CONFLICT
            return {"message": "This element already exists on the database."}


@app.post("/removeUser")
async def deleteUser(DelUser: DelUser, response: Response):
    request = db.delete_user(DelUser)
    match request:
        case ResultCode.SUCCESS:
            return {"message": "User deleted successfully"}
        case ResultCode.FAILED_TRANSACTION:
            response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
            return {"message": "An internal error ocurred"}


@app.post("/editUser")
async def edituser(EditUser: EditUser, response: Response):
    request = db.edit_user(EditUser)
    match request:
        case ResultCode.SUCCESS:
            return {"message": "Information edited successfully"}
        case ResultCode.FAILED_TRANSACTION:
            response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
            return {"message": "An internal error ocurred"}


@app.post("/createPost")
async def create_post(post: NewPost, response: Response):
    request = db.create_post(post)
    match request:
        case ResultCode.SUCCESS:
            return {"message": "Post created successfully"}
        case ResultCode.FAILED_TRANSACTION:
            response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
            return {"message": "An internal error ocurred"}


if __name__ == "__main__":
    uvicorn.run(app, port=8000, host="0.0.0.0")

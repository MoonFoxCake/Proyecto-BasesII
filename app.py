import uvicorn
from fastapi import FastAPI, Request, Form, HTTPException
from pydantic import BaseModel
from typing import Annotated

from models.task import Task



from db import Database  # Import your Database class

app = FastAPI()

db = Database()  # Initialize the database connection


@app.get("/")
def root():
    return{
        "message": "Hi"
    }


@app.post("/login")
def login(username: Annotated[str, Form()], password: Annotated[str, Form()]):
    if db.validate_user(username, password):
        return {"message": "Login successful"}
    else:
        raise HTTPException(status_code=401, detail="Not Registered or wrong data")


if __name__ == "__main__":
    uvicorn.run(app, port=8000, host="0.0.0.0")

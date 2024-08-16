from pydantic import BaseModel
from typing import Optional

class NewUser(BaseModel):
    name: str
    mail: str
    password: str
    role: int

class DelUser(BaseModel):
    UserID: int

class EditUser(BaseModel):
    UserID: int
    name: Optional[str] = None
    mail: Optional[str] = None
    password: Optional[str] = None
    role: Optional[int] = None

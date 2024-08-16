from pydantic import BaseModel


class NewUser(BaseModel):
    name: str
    mail: str
    password: str
    role: int

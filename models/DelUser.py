from pydantic import BaseModel
from typing import Optional

class DelUser(BaseModel):
    UserID: int

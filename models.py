from pydantic import BaseModel
from typing import Optional

class Todo(BaseModel):
    Id:Optional[int] = None
    task: str
    priority: str
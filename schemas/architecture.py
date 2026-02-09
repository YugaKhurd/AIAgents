from pydantic import BaseModel
from typing import List

class Service(BaseModel):
    name: str
    stack: str
    files: List[str]

class ArchitectureSpec(BaseModel):
    architecture: str
    services: List[Service]

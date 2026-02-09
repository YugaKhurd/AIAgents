from pydantic import BaseModel


class CodeTask(BaseModel):
    filename: str
    filepath: str
    language: str
    content: str
    description: str

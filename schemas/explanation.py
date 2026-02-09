from pydantic import BaseModel


class Explanation(BaseModel):
    filepath: str
    changes_made: str
    fixes_explanation: str

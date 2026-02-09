from pydantic import BaseModel
from typing import List


class BugReport(BaseModel):
    filepath: str
    lint_errors: List[str]
    runtime_errors: List[str]
    has_errors: bool

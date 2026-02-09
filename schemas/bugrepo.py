class BugReport(BaseModel):
    filename: str
    errors: str
    lint: str
    tests_failed: int

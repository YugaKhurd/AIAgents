from pathlib import Path
from agents.base_agent import BaseAgent
from tools.lint_tools import lint_python
from tools.run_tools import run_python
from schemas.bug_report import BugReport


class BugAgent(BaseAgent):
    def run(self, filepath: str) -> BugReport:
        path = Path(filepath)
        code = path.read_text()

        lint_errors = lint_python(filepath).split("\n") if lint_python(filepath) else []
        runtime_errors = run_python(filepath).split("\n") if run_python(filepath) else []

        has_errors = bool(lint_errors) or bool(runtime_errors)

        if not has_errors:
            return BugReport(
                filepath=filepath,
                lint_errors=[],
                runtime_errors=[],
                has_errors=False,
            )

        errors_text = "\n".join(lint_errors + runtime_errors)
        prompt = f"""Fix the following Python code.

Errors:
{errors_text}

Code:
{code}

Return ONLY the fixed Python code, no explanations."""

        fixed = self.llm.invoke(prompt).content
        path.write_text(fixed)

        lint_errors_2 = lint_python(filepath).split("\n") if lint_python(filepath) else []
        runtime_errors_2 = run_python(filepath).split("\n") if run_python(filepath) else []

        return BugReport(
            filepath=filepath,
            lint_errors=lint_errors_2,
            runtime_errors=runtime_errors_2,
            has_errors=bool(lint_errors_2) or bool(runtime_errors_2),
        )

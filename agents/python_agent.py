from pathlib import Path
from agents.base_agent import BaseAgent


class PythonAgent(BaseAgent):
    def run(self, filename: str, filepath: str, description: str) -> str:
        prompt = f"""Generate production-quality Python code.

File: {filename}
Description: {description}

Return ONLY valid Python code, no explanations."""

        response = self.llm.invoke(prompt)
        code = response.content

        path = Path(filepath)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(code)

        return code

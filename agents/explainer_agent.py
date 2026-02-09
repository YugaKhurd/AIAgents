from agents.base_agent import BaseAgent
from tools.diff_tools import get_diff
from schemas.explanation import Explanation


class ExplainerAgent(BaseAgent):
    def run(self, filepath: str, original_code: str) -> Explanation:
        from pathlib import Path

        current_code = Path(filepath).read_text()

        diff = get_diff(original_code, current_code)

        prompt = f"""Explain the changes made to fix this code.

Diff:
{diff}

Provide a clear, simple explanation of what was fixed."""

        explanation = self.llm.invoke(prompt).content

        return Explanation(
            filepath=filepath, changes_made=diff, fixes_explanation=explanation
        )

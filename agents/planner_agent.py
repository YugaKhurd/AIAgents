from agents.base_agent import BaseAgent
from schemas.architecture import ArchitectureSpec


class PlannerAgent(BaseAgent):
    def run(self, requirement: str) -> ArchitectureSpec:
        prompt = f"""You are a senior software architect.
Given a requirement, design the architecture and services.

Return ONLY a valid JSON object (no markdown, no extra text) with:
- architecture: description of the overall architecture
- services: list of services, each with name, stack (python/node/react), and files list

Example format:
{{
  "architecture": "Microservices architecture with Python backend and React frontend",
  "services": [
    {{
      "name": "api_server",
      "stack": "python",
      "files": ["main.py", "requirements.txt"]
    }},
    {{
      "name": "frontend",
      "stack": "react",
      "files": ["package.json", "App.jsx"]
    }}
  ]
}}

Requirement: {requirement}"""

        structured_llm = self.llm.with_structured_output(ArchitectureSpec)
        result = structured_llm.invoke(prompt)
        return result

from pathlib import Path
from agents import (
    PlannerAgent,
    PythonAgent,
    NodeAgent,
    ReactAgent,
    BugAgent,
    ExplainerAgent,
)


class WorkflowEngine:
    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

        self.planner = PlannerAgent()
        self.python_agent = PythonAgent()
        self.node_agent = NodeAgent()
        self.react_agent = ReactAgent()
        self.bug_agent = BugAgent()
        self.explainer = ExplainerAgent()

        self.agents = {
            "python": self.python_agent,
            "node": self.node_agent,
            "react": self.react_agent,
        }

    def run(self, requirement: str):
        print(f"\n=== Planning Architecture ===")
        spec = self.planner.run(requirement)
        print(f"Architecture: {spec.architecture}")

        for service in spec.services:
            print(f"\n=== Generating {service.name} ({service.stack}) ===")
            agent = self.agents.get(service.stack)

            if not agent:
                print(f"Unknown stack: {service.stack}")
                continue

            for filename in service.files:
                filepath = self.output_dir / service.name / filename
                print(f"Generating {filepath}")

                original_code = agent.run(
                    filename=filename,
                    filepath=str(filepath),
                    description=f"Generate {filename} for {service.name}",
                )

                if service.stack == "python":
                    print(f"Running bug detection on {filename}")
                    bug_report = self.bug_agent.run(str(filepath))

                    if not bug_report.has_errors:
                        print(f"✓ {filename} has no errors")
                    else:
                        print(f"  Fixed {len(bug_report.lint_errors)} lint errors")
                        print(
                            f"  Fixed {len(bug_report.runtime_errors)} runtime errors"
                        )

                    explanation = self.explainer.run(str(filepath), original_code)
                    print(f"  Changes: {explanation.fixes_explanation[:100]}...")

        print(f"\n=== Done ===")
        print(f"Output: {self.output_dir}")

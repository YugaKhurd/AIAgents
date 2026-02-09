import sys
from orchestrator.workflow_engine import WorkflowEngine


def main():
    if len(sys.argv) < 2:
        print("Usage: python run.py <requirement>")
        print("Example: python run.py 'Build a todo app with Python backend'")
        sys.exit(1)

    requirement = " ".join(sys.argv[1:])
    
    engine = WorkflowEngine(output_dir="generated_code")
    engine.run(requirement)


if __name__ == "__main__":
    main()

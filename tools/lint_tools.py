import subprocess


def lint_python(filepath: str) -> str:
    result = subprocess.run(
        ["flake8", filepath], capture_output=True, text=True
    )
    return result.stdout

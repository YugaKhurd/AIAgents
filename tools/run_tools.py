import subprocess


def run_python(filepath: str) -> str:
    result = subprocess.run(
        ["python", filepath], capture_output=True, text=True
    )
    return result.stderr

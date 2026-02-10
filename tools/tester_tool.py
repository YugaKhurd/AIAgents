import subprocess


def run_tests():
    return subprocess.run(["pytest"], capture_output=True, text=True).stdout

import difflib


def get_diff(original: str, modified: str) -> str:
    original_lines = original.split("\n")
    modified_lines = modified.split("\n")

    diff = difflib.unified_diff(
        original_lines, modified_lines, lineterm="", fromfile="original", tofile="modified"
    )

    return "\n".join(diff)

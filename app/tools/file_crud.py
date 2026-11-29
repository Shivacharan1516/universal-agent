import os
from langchain_core.tools import tool
from app.config import WORKSPACE_DIR


def _safe_path(filename: str) -> str:
    target = os.path.abspath(os.path.join(WORKSPACE_DIR, filename))
    if not target.startswith(WORKSPACE_DIR):
        raise ValueError("Access denied: file path escapes the workspace directory.")
    return target


@tool
def create_file(filename: str, content: str) -> str:
    """Create a new file with the given content in the workspace."""
    path = _safe_path(filename)
    if os.path.exists(path):
        return f"Error: '{filename}' already exists. Use update_file to modify it."
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return f"Created file '{filename}'."


@tool
def read_file(filename: str) -> str:
    """Read and return the content of a file from the workspace."""
    path = _safe_path(filename)
    if not os.path.exists(path):
        return f"Error: '{filename}' does not exist."
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


@tool
def update_file(filename: str, content: str, append: bool = False) -> str:
    """Update an existing file by overwriting or appending content."""
    path = _safe_path(filename)
    if not os.path.exists(path):
        return f"Error: '{filename}' does not exist. Use create_file first."
    mode = "a" if append else "w"
    with open(path, mode, encoding="utf-8") as f:
        f.write(content)
    action = "Appended to" if append else "Updated"
    return f"{action} file '{filename}'."


@tool
def delete_file(filename: str) -> str:
    """Delete a file from the workspace."""
    path = _safe_path(filename)
    if not os.path.exists(path):
        return f"Error: '{filename}' does not exist."
    os.remove(path)
    return f"Deleted file '{filename}'."

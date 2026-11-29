import io
import contextlib
from langchain_core.tools import tool


@tool
def run_python_code(code: str) -> str:
    """Execute Python code and return the printed stdout output or error trace."""
    stdout_capture = io.StringIO()
    local_env = {}
    try:
        with contextlib.redirect_stdout(stdout_capture):
            exec(code, {"__builtins__": __builtins__}, local_env)
        output = stdout_capture.getvalue().strip()
        return output if output else "Code executed successfully (no stdout output)."
    except Exception as e:
        return f"Python Execution Error: {type(e).__name__}: {e}"

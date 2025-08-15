from langchain_core.tools import tool
from .tools import Tools


@tool
def read_file(path: str) -> str:
    """Read a file and return its content."""
    return Tools.read_file(path)

@tool
def write_file(path: str) -> None:
    """Write content to a file."""
    return Tools.write_file(path, content)
    
tools = [
        read_file,
        write_file
    ]
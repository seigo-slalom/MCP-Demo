"""
My Task Helper - a tiny MCP server for the Copilot Studio demo.

It gives an AI agent two "tools":
  * add_task   - saves a to-do item
  * list_tasks - reads the to-do list back

Start it with:  python run.py solution/server.py
(run.py handles ports, security and the connection type for you.)
"""
import json
from pathlib import Path

from mcp.server.fastmcp import FastMCP

# Give the toolbox a name. Copilot Studio shows this name.
mcp = FastMCP("My Task Helper")

# Where the to-do list is stored (a simple file next to this script).
TASKS_FILE = Path(__file__).parent / "tasks.json"


def _load() -> list[str]:
    """Read the saved list (or start empty)."""
    if TASKS_FILE.exists():
        return json.loads(TASKS_FILE.read_text())
    return []


# @mcp.tool() turns a normal function into a "button" the AI agent can press.
# The sentence in quotes underneath is how the agent knows WHEN to press it.
@mcp.tool()
def add_task(task: str) -> str:
    """Add a new item to the user's to-do list. Use when the user asks to remember, add or save a task."""
    tasks = _load()
    tasks.append(task)
    TASKS_FILE.write_text(json.dumps(tasks, indent=2))
    print(f"[tool called] add_task -> {task}", flush=True)
    return f"Added: {task}. You now have {len(tasks)} task(s)."


@mcp.tool()
def list_tasks() -> list[str]:
    """Return every item on the user's to-do list. Use when the user asks what is on their list."""
    print("[tool called] list_tasks", flush=True)
    return _load()

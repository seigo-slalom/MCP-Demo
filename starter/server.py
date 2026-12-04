"""
My Task Helper - a beginner-friendly MCP server, built live with GitHub Copilot.

What is this?
  An MCP server is a little "toolbox" that an AI agent (like Copilot Studio)
  can use. This one has three tools:
    * add_task      - saves a to-do item
    * list_tasks    - reads the whole to-do list back
    * complete_task - removes a finished task by its number

Start it with:   python run.py starter/server.py
(run.py takes care of ports, security and the connection type for you.)
If anything goes wrong during the demo, use the finished version instead:
                 python run.py solution/server.py
"""

# ---------------------------------------------------------------------------
# 1. Bring in the helpers we need
# ---------------------------------------------------------------------------
# json    - lets us save and read the list in a simple text format
# Path    - helps us find files on the computer
# FastMCP - the official kit for building MCP servers
import json
from pathlib import Path

from mcp.server.fastmcp import FastMCP

# ---------------------------------------------------------------------------
# 2. Create the toolbox and give it a name
# ---------------------------------------------------------------------------
# Copilot Studio shows this name when it connects to the server.
mcp = FastMCP("My Task Helper")

# ---------------------------------------------------------------------------
# 3. Decide where the to-do list is stored
# ---------------------------------------------------------------------------
# A simple file called tasks.json, saved in the same folder as this script.
TASKS_FILE = Path(__file__).parent / "tasks.json"


# ---------------------------------------------------------------------------
# 4. A small helper that reads the saved list
# ---------------------------------------------------------------------------
# If the file exists, open it and return the list inside.
# If it doesn't exist yet (first run), start with an empty list.
def _load() -> list[str]:
    """Read the saved to-do list from tasks.json, or return an empty list if there isn't one yet."""
    if TASKS_FILE.exists():
        return json.loads(TASKS_FILE.read_text())
    return []


# ---------------------------------------------------------------------------
# 5. Tool #1: add a task
# ---------------------------------------------------------------------------
# @mcp.tool() turns a normal function into a "button" the AI agent can press.
# The sentence in quotes underneath tells the agent WHAT it does and WHEN to use it.
@mcp.tool()
def add_task(task: str) -> str:
    """Add a new item to the user's to-do list. Use when the user asks to remember, add or save a task."""
    # Show a message in the logs so the audience can see the tool being used.
    print(f"[tool called] add_task -> {task}", flush=True)

    # Read the current list, add the new item to the end, and save it back.
    tasks = _load()
    tasks.append(task)
    TASKS_FILE.write_text(json.dumps(tasks, indent=2))

    # Send a friendly confirmation back to the AI agent.
    return f"Added: {task}. You now have {len(tasks)} task(s)."


# ---------------------------------------------------------------------------
# 6. Tool #2: list all tasks
# ---------------------------------------------------------------------------
@mcp.tool()
def list_tasks() -> list[str]:
    """Return every item on the user's to-do list. Use when the user asks what is on their list."""
    # Show a message in the logs so the audience can see the tool being used.
    print("[tool called] list_tasks", flush=True)

    # Read the saved list and hand it back to the AI agent.
    return _load()


# ---------------------------------------------------------------------------
# 7. Tool #3: complete (remove) a task
# ---------------------------------------------------------------------------
# People count from 1 ("task number 1 is the first task"), but Python counts
# from 0, so we subtract 1 to find the right item.
@mcp.tool()
def complete_task(task_number: int) -> str:
    """Remove a task from the to-do list by its number (1 = first task). Use when the user says a task is done or wants to delete it."""
    # Show a message in the logs so the audience can see the tool being used.
    print(f"[tool called] complete_task -> {task_number}", flush=True)

    # Read the current list.
    tasks = _load()

    # If the number doesn't match a task, explain politely instead of crashing.
    if task_number < 1 or task_number > len(tasks):
        return f"There is no task number {task_number}. You have {len(tasks)} task(s)."

    # Take the task out of the list and save the shorter list back.
    removed = tasks.pop(task_number - 1)
    TASKS_FILE.write_text(json.dumps(tasks, indent=2))

    # Tell the AI agent which task was removed.
    return f"Completed: {removed}. You now have {len(tasks)} task(s) left."

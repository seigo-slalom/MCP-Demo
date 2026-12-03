# Presenter run-of-show (about 30 minutes)

## The day before

- [ ] Full dry run of every act below, start to finish.
- [ ] In Copilot Studio create an agent **Task Buddy** with **generative orchestration** on.
- [ ] Confirm the Ports tab lets you forward a port on your work laptop. If it's blocked, plan to use
      a GitHub Codespace (README, Step 1 Option B).

## 30 minutes before

- [ ] VS Code open on this repo, font zoomed in (`Ctrl/Cmd +` twice).
- [ ] Signed in to GitHub in VS Code (Accounts icon, bottom-left) - needed for Copilot **and** the tunnel.
- [ ] `pip install -r requirements.txt` done.
- [ ] Reset: `git checkout starter/server.py` and delete any `tasks.json`.
- [ ] Remove last time's MCP tool from Task Buddy (the tunnel address will be new).
- [ ] Copilot Studio open in a browser tab. Notifications off.

## Act 1 - "What is an MCP server?" (3 min)

*An AI agent is smart but can't touch your stuff. An MCP server is a small "toolbox" you hand it.
Each tool is a button the AI is allowed to press. MCP is the standard plug shape - USB-C for AI tools.*

## Act 2 - Build it with GitHub Copilot (7 min)

1. Open `starter/server.py` - show it's empty.
2. Copilot Chat -> **Agent** mode -> paste the **Build prompt** (`docs/COPILOT-PROMPTS.md`). Click **Keep**.
3. Paste the **Explain prompt** so the audience hears it in plain English.
4. Point at `@mcp.tool()` and the docstrings: *"This sentence is how the AI knows when to press the button."*

Fallback: if Copilot's output errors, use `solution/server.py` for the rest.

## Act 3 - Run it (3 min)

1. Terminal: `python run.py starter/server.py` (Mac: `python3`).
2. Show `Uvicorn running on http://0.0.0.0:8000`. *"It's running - but only my laptop can reach it."*

## Act 4 - Open a secure tunnel (4 min)

1. **Ports** tab (next to Terminal) -> **Forward a Port** -> `8000`.
2. Right-click the row -> **Port Visibility** -> **Public**.
3. Right-click -> **Copy Local Address**, paste into Notepad, add `/mcp` at the end.
4. *"Microsoft's dev tunnel gives my laptop a temporary web address. Close VS Code and the door closes."*

## Act 5 - Plug it into Copilot Studio (5 min)

1. Task Buddy -> **Tools** -> **Add a tool** -> **New tool** -> **Model Context Protocol**.
2. Name `My Task Helper`, description `Adds and lists items on my to-do list.`, URL from Act 4,
   Authentication **None** -> **Create**.
3. **Create a new connection** -> **Create** -> **Add to agent**.
4. Show that `add_task` and `list_tasks` were discovered automatically.

## Act 6 - Execute commands (5 min)

Keep the VS Code terminal visible next to the browser. In the **Test** pane:

1. `Add "book team lunch for Friday" to my list`
2. `Also remember to send the Q1 report`
3. `What's on my to-do list?`

Point at the terminal: `[tool called] add_task -> book team lunch for Friday`, then open `tasks.json`.
*"An agent in the cloud just pressed a button on my laptop."*

Optional: **Extend prompt** -> restart the server -> refresh the tool in Copilot Studio -> `Complete task 1`.

## Close (2 min)

- Recap: **Describe -> Copilot writes -> run -> tunnel -> connect -> ask.**
- Right-click the port -> **Stop Forwarding Port**; press Ctrl+C in the terminal.
- Share the repo link.

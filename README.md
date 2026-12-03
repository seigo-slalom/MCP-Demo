# Build Your Own MCP Server (no coding background needed)

Create a small AI "toolbox" in **VS Code** with help from **GitHub Copilot**, run it on your own
computer, and plug it into a **Microsoft Copilot Studio** agent that uses it from chat.
No cloud hosting or Azure account needed.

> **What is MCP?** The *Model Context Protocol* is a standard plug that lets AI agents use tools.
> An **MCP server** is a small program that offers those tools. In this demo the tools are
> "add a task" and "list my tasks", and a Copilot Studio agent calls them when you chat with it.

```mermaid
flowchart LR
    A[You chat with a<br/>Copilot Studio agent] --> B[Copilot Studio]
    B -- HTTPS --> C[VS Code port forwarding<br/>secure tunnel]
    C --> D[Your MCP server<br/>running on your computer]
    D --> E[(tasks.json)]
```

---

## What's in this repo

| Path | What it is |
|---|---|
| `starter/server.py` | Empty starting point. GitHub Copilot builds your server here. |
| `solution/server.py` | The finished, working server - use it if you get stuck. |
| `run.py` | Starts any server file. You never need to edit it. |
| `requirements.txt` | The one Python package this needs (`mcp`). |
| `.github/copilot-instructions.md` | House rules that steer GitHub Copilot to write code that works here. |
| `.vscode/mcp.json` | Lets VS Code itself test your server. |
| `.devcontainer/` | One-click cloud workspace with GitHub Codespaces (nothing to install). |
| `docs/COPILOT-PROMPTS.md` | Copy-and-paste prompts for GitHub Copilot. |
| `docs/DEMO-SCRIPT.md` | Presenter run-of-show for a live demo. |
| `docs/TROUBLESHOOTING.md` | Common problems and fixes. |

---

## Before you start (one-time, about 15 minutes)

1. **VS Code** - <https://code.visualstudio.com>
2. **A GitHub account** with **GitHub Copilot** (Copilot Free works). You also use it to sign in for the tunnel.
3. **Python 3.10+** - <https://www.python.org/downloads/> (Windows: tick **Add python.exe to PATH**).
4. **Microsoft Copilot Studio** access with permission to create an agent: <https://copilotstudio.microsoft.com>.

> Don't want to install Python? Use **GitHub Codespaces** (Step 1, Option B).

---

## Step 1 - Get the code

**Option A: on your computer**
1. VS Code -> `Ctrl+Shift+P` (Mac: `Cmd+Shift+P`) -> **Git: Clone** -> paste this repo's URL -> **Open**.
2. Click **Accounts** (bottom-left) and sign in with GitHub.
3. **Terminal -> New Terminal**, then:
   ```bash
   pip install -r requirements.txt
   ```
   (Mac: `pip3`.)

**Option B: GitHub Codespaces**
1. On this repo's GitHub page: **Code -> Codespaces -> Create codespace on main**.
2. Wait ~2 minutes. Everything installs automatically.

---

## Step 2 - Build the server with GitHub Copilot

1. Open `starter/server.py`.
2. Open Copilot Chat (`Ctrl+Alt+I`, Mac: `Cmd+Ctrl+I`) and pick **Agent** mode.
3. Paste the **Build prompt** from [`docs/COPILOT-PROMPTS.md`](docs/COPILOT-PROMPTS.md).
4. Review and click **Keep**. Optional: paste the **Explain prompt** for a plain-English tour.

Stuck? Use `solution/server.py` everywhere this guide says `starter/server.py`.

---

## Step 3 - Run it

```bash
python run.py starter/server.py
```
(Mac: `python3`.) Look for:
```text
Uvicorn running on http://0.0.0.0:8000
```
**Leave this terminal running** for the rest of the demo. Your server is at
`http://localhost:8000/mcp`, but only your computer can reach it - Step 4 fixes that.

Optional check: open `.vscode/mcp.json`, click **Start** above `my-task-helper`, then ask Copilot Chat
(Agent mode) to "add buy milk to my task list".

---

## Step 4 - Open a secure tunnel

Copilot Studio runs in the cloud, so it needs a web address for your server. VS Code has this built in
(it uses Microsoft dev tunnels):

1. Click the **Ports** tab next to **Terminal** (or `Ctrl+Shift+P` -> **Ports: Focus on Ports View**).
2. Click **Forward a Port** and type `8000`. Sign in with GitHub if asked.
3. Right-click the new row -> **Port Visibility** -> **Public**.
4. Right-click again -> **Copy Local Address**.
5. Paste it somewhere and **add `/mcp` to the end**, for example:
   ```text
   https://a1b2c3d4-8000.usw2.devtunnels.ms/mcp
   ```

**Using Codespaces?** Port 8000 appears in **Ports** automatically. Set it to **Public**, copy the
address (`https://<name>-8000.app.github.dev`) and add `/mcp`.

> **Public means anyone with the link can use your tools while it's running.** Use it for demos only,
> and stop it when you're done (or add the optional API key below).

---

## Step 5 - Connect it to a Copilot Studio agent

1. Go to <https://copilotstudio.microsoft.com> and create (or open) an agent, e.g. **Task Buddy**.
2. In the agent's **Settings**, make sure **Generative orchestration** is **On**.
3. **Tools** -> **Add a tool** -> **New tool** -> **Model Context Protocol**.
4. Fill in:
   - **Server name:** `My Task Helper`
   - **Server description:** `Adds and lists items on my to-do list.`
   - **Server URL:** your tunnel address ending in `/mcp`
   - **Authentication:** `None`
5. **Create** -> **Create a new connection** -> **Create** -> **Add to agent**.
6. Open the tool - `add_task` and `list_tasks` should be listed.

---

## Step 6 - Talk to your agent

In Copilot Studio's **Test** pane:
```text
Add "book team lunch for Friday" to my list
```
```text
What's on my to-do list?
```
Watch the VS Code terminal: `[tool called] add_task -> book team lunch for Friday`.
Open `tasks.json` - the agent wrote it through your server.

---

## Step 7 - Make it yours

Use the **Extend prompt** in [`docs/COPILOT-PROMPTS.md`](docs/COPILOT-PROMPTS.md). Then press `Ctrl+C`
in the server terminal, run Step 3 again, and refresh the tool in Copilot Studio.

---

## When you're finished

- **Ports** -> right-click -> **Stop Forwarding Port**.
- Click the server terminal and press `Ctrl+C`.
- Codespaces: stop it at <https://github.com/codespaces> so it doesn't use your free hours.

## Optional: lock the tunnel with an API key

Start the server with a password of your choice:

```bash
# Mac / Linux / Codespaces
MCP_API_KEY="pick-a-long-secret" python run.py starter/server.py
```
```powershell
# Windows PowerShell
$env:MCP_API_KEY="pick-a-long-secret"; python run.py starter/server.py
```
In Copilot Studio choose **Authentication: API key** -> **Header** -> header name `x-api-key`, and enter
the same secret when you create the connection.

## Good to know

- **The server only works while your computer is on, VS Code is open and the server is running.**
- **The tunnel address can change** when you stop forwarding or restart VS Code. Re-add the tool in
  Copilot Studio with the new address.
- **Company rules apply.** Some organizations block dev tunnels or MCP connectors. If so, try
  Codespaces or ask IT.
- Copilot Studio supports the **Streamable HTTP** transport only (not SSE) - `run.py` uses it.

Having trouble? See [`docs/TROUBLESHOOTING.md`](docs/TROUBLESHOOTING.md).

## Learn more

- Copilot Studio + MCP: <https://learn.microsoft.com/microsoft-copilot-studio/agent-extend-action-mcp>
- VS Code port forwarding: <https://code.visualstudio.com/docs/debugtest/port-forwarding>
- MCP Python SDK: <https://github.com/modelcontextprotocol/python-sdk>
- Model Context Protocol: <https://modelcontextprotocol.io>

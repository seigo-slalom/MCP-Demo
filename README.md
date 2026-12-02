# Build Your Own MCP Server (no coding background needed)

Create a small AI "toolbox" in **VS Code** with help from **GitHub Copilot**, host it on
**Azure** with one script, and plug it into a **Microsoft Copilot Studio** agent that uses it from chat.

> **What is MCP?** The *Model Context Protocol* is a standard plug that lets AI agents use tools.
> An **MCP server** is a small program that offers those tools. In this demo the tools are
> "add a task" and "list my tasks", and a Copilot Studio agent calls them when you chat with it.

```mermaid
flowchart LR
    A[You chat with a<br/>Copilot Studio agent] --> B[Copilot Studio]
    B -- "HTTPS + API key" --> C[Your MCP server<br/>Azure Container Apps]
    C --> D[(tasks.json)]
    E[VS Code +<br/>GitHub Copilot] -- "deploy script" --> C
```

---

## What's in this repo

| Path | What it is |
|---|---|
| `starter/server.py` | Empty starting point. GitHub Copilot builds your server here. |
| `solution/server.py` | The finished, working server - use it if you get stuck. |
| `run.py` | Starts any server file, locally or in Azure. You never need to edit it. |
| `scripts/deploy-azure.sh` / `.ps1` | One command that puts your server on Azure and prints the URL + API key. |
| `scripts/show-logs.sh` | Live log from Azure, so you can watch the agent call your tools. |
| `scripts/cleanup-azure.sh` / `.ps1` | Deletes everything in Azure when you're done. |
| `Dockerfile` | The packaging recipe Azure uses. You never need to edit it. |
| `.github/copilot-instructions.md` | House rules that steer GitHub Copilot to write code that works here. |
| `.vscode/mcp.json` | Lets VS Code itself test your server. |
| `.devcontainer/` | One-click cloud workspace with GitHub Codespaces (nothing to install). |
| `docs/COPILOT-PROMPTS.md` | Copy-and-paste prompts for GitHub Copilot. |
| `docs/DEMO-SCRIPT.md` | Presenter run-of-show for a live demo. |
| `docs/TROUBLESHOOTING.md` | Common problems and fixes. |

---

## Before you start (one-time, about 20 minutes)

1. **VS Code** - <https://code.visualstudio.com>
2. **A GitHub account** with **GitHub Copilot** (Copilot Free works).
3. **Python 3.10+** - <https://www.python.org/downloads/> (Windows: tick **Add python.exe to PATH**).
4. **Azure CLI** - Windows: `winget install -e --id Microsoft.AzureCLI` · Mac: `brew install azure-cli`
   · or see <https://learn.microsoft.com/cli/azure/install-azure-cli>.
5. **An Azure subscription** - a free trial works: <https://azure.microsoft.com/free>.
6. **Microsoft Copilot Studio** access with permission to create an agent: <https://copilotstudio.microsoft.com>.

> Don't want to install anything? Use **GitHub Codespaces** (Step 1, Option B) - Python and the
> Azure CLI come pre-installed. You still need items 2, 5 and 6.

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

## Step 3 - Test it on your computer

```bash
python run.py starter/server.py
```
(Mac: `python3`.) Look for `Uvicorn running on http://0.0.0.0:8000`.

Optional: open `.vscode/mcp.json`, click **Start** above `my-task-helper-local`, and Copilot Chat
(Agent mode) can now use your tools too - try "add buy milk to my task list".

Press `Ctrl+C` to stop it when you're happy.

---

## Step 4 - Sign in to Azure

```bash
az login
```
Codespaces: `az login --use-device-code`. If you have more than one subscription (for example a
work one), pick the trial:
```bash
az account list -o table
az account set --subscription "<your trial subscription name>"
```

---

## Step 5 - Deploy to Azure (one command)

Mac / Linux / Codespaces:
```bash
bash scripts/deploy-azure.sh starter/server.py
```
Windows PowerShell:
```powershell
.\scripts\deploy-azure.ps1 -ServerFile starter/server.py
```

The first run takes about 5-8 minutes. It creates a resource group (`rg-mcp-demo`), a container
registry and an **Azure Container Apps** app, then prints:

```text
================ Paste these into Copilot Studio ================
Server URL : https://mcp-task-helper.<random>.eastus.azurecontainerapps.io/mcp
Auth type  : API key  |  Header  |  Header name: x-api-key
API key    : <a long random key>
=================================================================
```

Keep these handy. They're also saved in `.azure-demo.env` (this file is never committed to Git).
Run the same command again any time you change your server - the URL and key stay the same.

> Prefer to let Copilot do it? Paste the **Deploy prompt** from `docs/COPILOT-PROMPTS.md`.

---

## Step 6 - Connect it to a Copilot Studio agent

1. Go to <https://copilotstudio.microsoft.com> and create (or open) an agent, e.g. **Task Buddy**.
2. In the agent's **Settings**, make sure **Generative orchestration** is **On**.
3. **Tools** -> **Add a tool** -> **New tool** -> **Model Context Protocol**.
4. Fill in:
   - **Server name:** `My Task Helper`
   - **Server description:** `Adds and lists items on my to-do list.`
   - **Server URL:** the Server URL from Step 5 (ends in `/mcp`)
   - **Authentication:** **API key** -> Type **Header** -> Header name `x-api-key`
5. **Create** -> **Create a new connection** -> paste the **API key** -> **Create** -> **Add to agent**.
6. Open the tool - `add_task` and `list_tasks` should be listed.

---

## Step 7 - Talk to your agent

Optional: in a terminal run `bash scripts/show-logs.sh` to watch the server live.

In Copilot Studio's **Test** pane:
```text
Add "book team lunch for Friday" to my list
```
```text
What's on my to-do list?
```
The log shows `[tool called] add_task -> book team lunch for Friday` - the agent used your server in Azure.

---

## Step 8 - Make it yours

Use the **Extend prompt** in [`docs/COPILOT-PROMPTS.md`](docs/COPILOT-PROMPTS.md), test locally (Step 3),
redeploy (Step 5), then refresh the tool in Copilot Studio.

---

## When you're finished - clean up

```bash
bash scripts/cleanup-azure.sh        # Windows: .\scripts\cleanup-azure.ps1
```
This deletes the `rg-mcp-demo` resource group and everything in it, so nothing keeps using your credit.

## Good to know

- **Cost:** Container Apps, a Basic container registry and a log workspace cost a small amount per day,
  normally well inside free-trial credit. The script keeps **one** copy running so the agent never
  waits for a cold start. Clean up when you're done.
- **Security:** the API key keeps strangers out. Don't share it or commit it. For real use, consider
  OAuth (Copilot Studio supports it) and keep secrets in Azure Key Vault.
- **Data:** tasks are stored in a file inside the container and disappear on restart or redeploy.
  Fine for a demo; real tools would use a database.
- **Company rules apply:** some organizations restrict MCP connectors through Power Platform data
  policies. If Copilot Studio blocks the tool, ask your admin.
- Copilot Studio supports the **Streamable HTTP** transport only (not SSE) - `run.py` uses it.

### No Azure? Use a VS Code tunnel instead

1. `python run.py starter/server.py`
2. **Ports** tab -> **Forward a Port** -> `8000` -> right-click -> **Port Visibility** -> **Public**.
3. Right-click -> **Copy Local Address**, add `/mcp`, and use **Authentication: None** in Copilot Studio.
4. The URL works only while VS Code is open and may change each time. Anyone with the link can use it, so stop it afterwards.

Having trouble? See [`docs/TROUBLESHOOTING.md`](docs/TROUBLESHOOTING.md).

## Learn more

- Copilot Studio + MCP: <https://learn.microsoft.com/microsoft-copilot-studio/agent-extend-action-mcp>
- `az containerapp up`: <https://learn.microsoft.com/azure/container-apps/containerapp-up>
- MCP Python SDK: <https://github.com/modelcontextprotocol/python-sdk>
- Model Context Protocol: <https://modelcontextprotocol.io>

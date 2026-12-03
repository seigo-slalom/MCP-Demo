# Troubleshooting

| What you see | What it means | Fix |
|---|---|---|
| `python` is not recognized | Python isn't installed or not on PATH | Install Python 3.10+ from python.org and tick **Add python.exe to PATH**. On Mac use `python3`. |
| `ModuleNotFoundError: No module named 'mcp'` | Package not installed | `pip install -r requirements.txt` (Mac: `pip3`). |
| `has no mcp = FastMCP(...) line yet` | Starter file is still empty, or Copilot used another name | Run the Build prompt again, or use `solution/server.py`. |
| `Address already in use` / port 8000 busy | The server is already running | Press Ctrl+C in the other terminal (or close it), then start again. |
| No **Ports** tab | Panel is hidden | `Ctrl+Shift+P` -> **Ports: Focus on Ports View**. |
| Port forwarding asks you to sign in | Tunnels need a GitHub or Microsoft account | Sign in when prompted (Accounts icon, bottom-left). |
| Port forwarding is greyed out or fails | Your organization blocks dev tunnels | Use a GitHub Codespace (README Step 1, Option B) or ask IT. |
| Browser shows a sign-in / "continue" page for the tunnel | Port is still Private | Right-click the port -> **Port Visibility** -> **Public**. |
| Copilot Studio can't connect | URL missing `/mcp`, port Private, or server stopped | Check all three: URL ends in `/mcp`, port is Public, terminal still shows the server running. |
| `421 Invalid Host header` | Server wasn't started with `run.py` | Start it with `python run.py <file>`. |
| `401 Missing or wrong API key` | You turned on the optional API key | Use **API key** auth in Copilot Studio (Header, `x-api-key`) with the same key, or remove `MCP_API_KEY`. |
| Server found but no tools | Tools changed after you added it | Restart the server, then refresh the tool in Copilot Studio. |
| Agent answers but never uses the tool | Generative orchestration is off, or tool descriptions are vague | Turn on generative orchestration; make each docstring say when to use the tool. |
| Blocked by a data policy | Your organization's Power Platform rules block MCP connectors | Ask your Power Platform admin, or use a developer environment. |
| Tunnel address changed | You stopped forwarding or restarted VS Code | Remove the tool in Copilot Studio and add it again with the new address. |

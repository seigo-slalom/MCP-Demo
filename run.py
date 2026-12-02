"""
run.py - starts any MCP server file in this repo, locally or in Azure.

    python run.py solution/server.py      # the finished example
    python run.py starter/server.py       # the one you build with GitHub Copilot

You never need to edit this file. It takes care of the "plumbing" so the
server files can stay short and readable:
  * uses the Streamable HTTP transport (the only one Copilot Studio supports)
  * listens on the port in the PORT setting (8000 if not set)
  * if an MCP_API_KEY setting exists (it does in Azure), every request must send
    that key in an "x-api-key" header - otherwise it is turned away
"""
import importlib.util
import os
import secrets
import sys
from pathlib import Path

import uvicorn
from mcp.server.transport_security import TransportSecuritySettings


def load_server(path: str):
    """Import the server file and return the `mcp` object it creates."""
    file = Path(path).resolve()
    if not file.exists():
        sys.exit(f"Can't find {path}. Check the file name and try again.")
    spec = importlib.util.spec_from_file_location("demo_server", file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if not hasattr(module, "mcp"):
        sys.exit(f"{path} has no `mcp = FastMCP(...)` line yet. Build it first (see docs/COPILOT-PROMPTS.md).")
    return module.mcp


class ApiKeyGuard:
    """A tiny doorman: only lets requests in when they carry the right x-api-key header."""

    def __init__(self, app, key: str):
        self.app, self.key = app, key

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http":
            headers = dict(scope.get("headers") or [])
            given = headers.get(b"x-api-key", b"").decode()
            if not secrets.compare_digest(given, self.key):
                await send({"type": "http.response.start", "status": 401,
                            "headers": [(b"content-type", b"text/plain")]})
                await send({"type": "http.response.body", "body": b"Missing or wrong API key"})
                return
        await self.app(scope, receive, send)


def main():
    server_file = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("SERVER_FILE", "solution/server.py")
    mcp = load_server(server_file)

    # Copilot Studio works best with stateless servers.
    mcp.settings.stateless_http = True
    # Tunnels and Azure change the "Host" header, so this check is switched off.
    mcp.settings.transport_security = TransportSecuritySettings(enable_dns_rebinding_protection=False)

    app = mcp.streamable_http_app()          # serves the server at /mcp
    api_key = os.environ.get("MCP_API_KEY")
    if api_key:
        app = ApiKeyGuard(app, api_key)
        print("API key protection: ON (send it in the x-api-key header)", flush=True)
    else:
        print("API key protection: OFF (fine on your own computer)", flush=True)

    port = int(os.environ.get("PORT", "8000"))
    print(f"MCP endpoint: http://localhost:{port}/mcp", flush=True)
    uvicorn.run(app, host="0.0.0.0", port=port)


if __name__ == "__main__":
    main()

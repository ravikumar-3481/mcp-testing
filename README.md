# test-mcp-server

A minimal MCP server for testing — 5 generic tools you can call from any
MCP-compatible AI client to verify everything is wired up correctly.

## Tools included

| Tool | What it does |
|---|---|
| `echo` | Repeats back a message — basic connectivity check |
| `calculate` | Evaluates a math expression (`sqrt(16) + 2**3`) |
| `get_current_time` | Returns current time with an optional UTC offset |
| `text_transform` | upper / lower / reverse / word_count / char_count on text |
| `list_server_tools` | Lists all tools on the server (meta self-check) |

## 1. Install dependencies

```bash
pip install -r requirements.txt
```

If you hit a "Cannot uninstall PyJWT" error on some systems:
```bash
pip install -r requirements.txt --ignore-installed PyJWT
```

## 2. Run it locally (stdio) — for Claude Desktop / Claude Code

```bash
python server.py
```

Don't run this directly in a terminal and expect output — stdio servers
are meant to be launched *by* a client, not run standalone. To connect it
to Claude Desktop, add this to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "test-mcp-server": {
      "command": "python",
      "args": ["/absolute/path/to/server.py"]
    }
  }
}
```

Restart Claude Desktop and you should see the 5 tools available.

## 3. Run it as a remote server (Streamable HTTP) — for ANY MCP client

```bash
python server.py --http
```

This starts an HTTP server (default `http://127.0.0.1:8000/mcp`). Any
MCP client that supports remote/HTTP servers — not just ones on your
machine — can connect to this URL. To actually make it reachable by
other people or other machines, deploy it (Render, Railway, Fly.io, a
VPS, etc.) and use the public URL instead of localhost.

## 4. Test with MCP Inspector (recommended first step either way)

```bash
npx @modelcontextprotocol/inspector
```

Point it at your stdio command or your HTTP URL and call each tool
manually — this is the fastest way to confirm the server behaves
correctly before plugging it into a real AI client.

## Notes

- This server has **no authentication** — fine for local testing, not
  safe to deploy publicly as-is. Add API-key or OAuth checks before
  exposing it on the internet.
- `calculate` uses a restricted `eval` (no builtins, only `math`
  functions) — reasonable for a test tool, but don't reuse this pattern
  for anything handling untrusted production input without further
  hardening.
# MCP server config snippets

Server: `python mcp/server.py` (stdio, JSON-RPC 2.0, stdlib-only).
Requires `data/*.json` to be populated for useful results.

Tools exposed: `list_pathways`, `list_events`, `get_requirements(profile)`,
`get_requirement(id)`, `get_source(id)`, `search(query)`.

## Claude Desktop (`claude_desktop_config.json`)

```json
{
  "mcpServers": {
    "aafdid": {
      "command": "python",
      "args": ["/absolute/path/to/aafdid-open/mcp/server.py"]
    }
  }
}
```

## Claude Code (`.mcp.json` at repo root)

```json
{
  "mcpServers": {
    "aafdid": {
      "command": "python",
      "args": ["${workspaceFolder}/mcp/server.py"]
    }
  }
}
```

## Generic stdio client

Send one JSON-RPC message per line on stdin:

```json
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}
{"jsonrpc":"2.0","id":2,"method":"tools/list"}
{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"list_pathways","arguments":{}}}
{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"get_requirements","arguments":{"profile":{"pathway_id":"mca","acat":"ACAT I","is_mdap":true,"current_event_id":"mca.ms_b","unknown_fields":["contract_value_dollars"]}}}}
```

## Smoke test without a client

```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' \
              '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' | python mcp/server.py
```

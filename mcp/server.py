#!/usr/bin/env python3
"""Zero-dependency MCP server (stdio JSON-RPC 2.0) exposing the AAFDID dataset.

Tools: list_pathways, list_events, get_requirements(profile),
get_requirement(id), get_source(id), search(query).

Run:  python mcp/server.py            (reads one JSON-RPC message per line on
                                       stdin, writes responses to stdout)

Claude Desktop config snippet (mcp/README.md has more):

  "mcpServers": {
    "aafdid": {
      "command": "python",
      "args": ["/abs/path/to/aafdid-open/mcp/server.py"]
    }
  }

Implements the minimal subset of MCP needed for tool use over stdio:
initialize, tools/list, tools/call. No third-party packages required.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

TOOLS = [
    {"name": "list_pathways", "description":
     "List all AAF pathways with governing DoDI and requirements status.",
     "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False}},
    {"name": "list_events", "description":
     "List lifecycle events for a pathway in sequence order.",
     "inputSchema": {"type": "object", "required": ["pathway_id"],
                     "properties": {"pathway_id": {"type": "string"}},
                     "additionalProperties": False}},
    {"name": "get_requirements", "description":
     "Resolve applicable/undetermined/not-applicable requirements for a program profile.",
     "inputSchema": {"type": "object", "required": ["profile"],
                     "properties": {"profile": {"type": "object"}},
                     "additionalProperties": False}},
    {"name": "get_requirement", "description": "Get one full requirement record by id.",
     "inputSchema": {"type": "object", "required": ["id"],
                     "properties": {"id": {"type": "string"}},
                     "additionalProperties": False}},
    {"name": "get_source", "description": "Get one binding-source record by id.",
     "inputSchema": {"type": "object", "required": ["id"],
                     "properties": {"id": {"type": "string"}},
                     "additionalProperties": False}},
    {"name": "search", "description":
     "Case-insensitive substring search across requirement names, summaries, notes.",
     "inputSchema": {"type": "object", "required": ["query"],
                     "properties": {"query": {"type": "string"}},
                     "additionalProperties": False}},
]


def load(name):
    p = DATA / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []


def call_tool(name: str, args: dict):
    if name == "list_pathways":
        return load("pathways.json")
    if name == "list_events":
        ev = [e for e in load("events.json")
              if e["pathway_id"] == args.get("pathway_id")]
        return sorted(ev, key=lambda e: e["sequence"])
    if name == "get_requirements":
        sys.path.insert(0, str(ROOT / "tools"))
        from resolve import resolve  # noqa: PLC0415
        return resolve(args["profile"])
    if name == "get_requirement":
        for r in load("requirements.json"):
            if r["id"] == args.get("id"):
                return r
        raise ValueError(f"unknown requirement id: {args.get('id')}")
    if name == "get_source":
        for s in load("sources.json"):
            if s["id"] == args.get("id"):
                return s
        raise ValueError(f"unknown source id: {args.get('id')}")
    if name == "search":
        q = args.get("query", "").lower()
        hits = []
        for r in load("requirements.json"):
            hay = " ".join([r["name"], r.get("plain_language_summary", ""),
                            r.get("notes") or "", r.get("applicability_prose", "")]).lower()
            if q in hay:
                hits.append({"id": r["id"], "name": r["name"],
                             "pathway_ids": r["pathway_ids"]})
        return hits
    raise ValueError(f"unknown tool: {name}")


def handle(msg: dict) -> dict | None:
    method = msg.get("method")
    mid = msg.get("id")
    if method == "initialize":
        return {"jsonrpc": "2.0", "id": mid,
                "result": {"protocolVersion": "2024-11-05",
                           "capabilities": {"tools": {}},
                           "serverInfo": {"name": "aafdid-open", "version": "0.1.0"}}}
    if method == "notifications/initialized":
        return None
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": mid, "result": {"tools": TOOLS}}
    if method == "tools/call":
        try:
            result = call_tool(msg["params"]["name"], msg["params"].get("arguments", {}))
            text = json.dumps(result, indent=2, ensure_ascii=False) \
                if not isinstance(result, str) else result
            return {"jsonrpc": "2.0", "id": mid,
                    "result": {"content": [{"type": "text", "text": text}]}}
        except Exception as exc:  # noqa: BLE001 - surface as tool error
            return {"jsonrpc": "2.0", "id": mid,
                    "result": {"isError": True,
                               "content": [{"type": "text", "text": repr(exc)}]}}
    if mid is not None:
        return {"jsonrpc": "2.0", "id": mid,
                "error": {"code": -32601, "message": f"method not found: {method}"}}
    return None


def main() -> int:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        resp = handle(msg)
        if resp is not None:
            print(json.dumps(resp, ensure_ascii=False), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

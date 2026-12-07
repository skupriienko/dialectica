"""MCP 2026-07-28 stdio JSON-RPC 2.0 server for dialectica-kahneman-solomon."""

from __future__ import annotations

import json
import sys
from typing import Any, BinaryIO

from .engine import (
    compile_popper_falsifier,
    reframe_solomon_illeism,
    scan_kahneman_biases,
    synthesize_dialectica,
)

MCP_PROTOCOL_VERSION = "2026-07-28"
MAX_MESSAGE_BYTES = 4 * 1024 * 1024  # 4 MiB stdio frame guard
SERVER_NAME = "dialectica-kahneman-solomon"
SERVER_VERSION = "1.0.0"

_TOOLS: list[dict[str, Any]] = [
    {
        "name": "dialectica_synthesize",
        "description": "Deconstruct CBT distortions and synthesize Thesis and Antithesis.",
        "inputSchema": {
            "type": "object",
            "properties": {"thesis": {"type": "string"}, "antithesis": {"type": "string"}},
            "required": ["thesis", "antithesis"],
        },
    },
    {
        "name": "kahneman_scan_biases",
        "description": "Scan text for Kahneman System-1 heuristics (sunk cost, anchoring, framing, availability).",
        "inputSchema": {
            "type": "object",
            "properties": {"text": {"type": "string"}},
            "required": ["text"],
        },
    },
    {
        "name": "solomon_illeism_reframe",
        "description": "Reframe 1st-person narrative into 3rd-person Illeism perspective.",
        "inputSchema": {
            "type": "object",
            "properties": {"text": {"type": "string"}, "observer_name": {"type": "string", "default": "Observer"}},
            "required": ["text"],
        },
    },
    {
        "name": "popper_compile_falsifier",
        "description": "Compile a claim into a Popperian falsifiability score and refutation condition.",
        "inputSchema": {
            "type": "object",
            "properties": {"claim": {"type": "string"}},
            "required": ["claim"],
        },
    },
]


def _jsonrpc_result(req_id: Any, result: Any) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "result": result}


def _jsonrpc_error(req_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def _tool_text_result(payload: Any, *, is_error: bool = False) -> dict[str, Any]:
    return {
        "content": [{"type": "text", "text": json.dumps(payload, indent=2)}],
        "isError": is_error,
    }


def _dispatch_tool(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name == "dialectica_synthesize":
        thesis = arguments.get("thesis")
        antithesis = arguments.get("antithesis")
        if not isinstance(thesis, str) or not isinstance(antithesis, str):
            return _tool_text_result({"error": "'thesis' and 'antithesis' must be strings."}, is_error=True)
        return _tool_text_result(synthesize_dialectica(thesis, antithesis).to_dict())

    if name == "kahneman_scan_biases":
        text = arguments.get("text")
        if not isinstance(text, str):
            return _tool_text_result({"error": "'text' must be a string."}, is_error=True)
        return _tool_text_result(scan_kahneman_biases(text).to_dict())

    if name == "solomon_illeism_reframe":
        text = arguments.get("text")
        obs = str(arguments.get("observer_name", "Observer"))
        if not isinstance(text, str):
            return _tool_text_result({"error": "'text' must be a string."}, is_error=True)
        return _tool_text_result(reframe_solomon_illeism(text, observer_name=obs).to_dict())

    if name == "popper_compile_falsifier":
        claim = arguments.get("claim")
        if not isinstance(claim, str):
            return _tool_text_result({"error": "'claim' must be a string."}, is_error=True)
        return _tool_text_result(compile_popper_falsifier(claim).to_dict())

    return _tool_text_result({"error": f"Unknown tool: {name}"}, is_error=True)


def handle_jsonrpc(request: dict[str, Any]) -> dict[str, Any] | None:
    """Process a single MCP JSON-RPC 2.0 request dict and return response dict (or None for notifications)."""
    req_id = request.get("id")
    method = request.get("method")
    if request.get("jsonrpc") != "2.0" or not isinstance(method, str):
        return _jsonrpc_error(req_id, -32600, "Invalid Request: expected jsonrpc='2.0' and string method.")

    params = request.get("params")
    if params is None:
        params_dict: dict[str, Any] = {}
    elif isinstance(params, dict):
        params_dict = params
    else:
        return _jsonrpc_error(req_id, -32602, "Invalid params: expected JSON object.")

    if method == "notifications/initialized" or method.startswith("notifications/"):
        return None

    if method == "initialize":
        return _jsonrpc_result(
            req_id,
            {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        )

    if method == "ping":
        return _jsonrpc_result(req_id, {})

    if method == "tools/list":
        return _jsonrpc_result(req_id, {"tools": _TOOLS})

    if method == "tools/call":
        tool_name = params_dict.get("name")
        arguments = params_dict.get("arguments", {})
        if not isinstance(tool_name, str) or not isinstance(arguments, dict):
            return _jsonrpc_error(req_id, -32602, "Invalid tools/call params: expected 'name' and 'arguments' object.")
        if tool_name not in {t["name"] for t in _TOOLS}:
            return _jsonrpc_error(req_id, -32601, f"Tool not found: {tool_name}")
        return _jsonrpc_result(req_id, _dispatch_tool(tool_name, arguments))

    return _jsonrpc_error(req_id, -32601, f"Method not found: {method}")


def handle_raw_line(raw_line: bytes) -> bytes | None:
    """Process a single raw UTF-8 JSON-RPC line with strict 4 MiB guard."""
    if len(raw_line) > MAX_MESSAGE_BYTES:
        err = _jsonrpc_error(None, -32600, f"Message exceeds maximum allowed size of {MAX_MESSAGE_BYTES} bytes.")
        return (json.dumps(err) + "\n").encode("utf-8")

    stripped = raw_line.strip()
    if not stripped:
        return None

    try:
        parsed = json.loads(stripped.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        err = _jsonrpc_error(None, -32700, f"Parse error: {exc}")
        return (json.dumps(err) + "\n").encode("utf-8")

    if not isinstance(parsed, dict):
        err = _jsonrpc_error(None, -32600, "Invalid Request: expected JSON object.")
        return (json.dumps(err) + "\n").encode("utf-8")

    resp = handle_jsonrpc(parsed)
    if resp is None:
        return None
    return (json.dumps(resp) + "\n").encode("utf-8")


def serve_stdio(stdin: BinaryIO | None = None, stdout: BinaryIO | None = None) -> int:
    """Run the MCP stdio JSON-RPC 2.0 loop until EOF."""
    in_stream = stdin or sys.stdin.buffer
    out_stream = stdout or sys.stdout.buffer

    while True:
        raw_line = in_stream.readline(MAX_MESSAGE_BYTES + 1)
        if not raw_line:
            break
        if len(raw_line) > MAX_MESSAGE_BYTES and not raw_line.endswith(b"\n"):
            while True:
                chunk = in_stream.read(65536)
                if not chunk or b"\n" in chunk:
                    break
        response_bytes = handle_raw_line(raw_line)
        if response_bytes is not None:
            out_stream.write(response_bytes)
            out_stream.flush()
    return 0


def main(argv: list[str] | None = None) -> int:
    """Entrypoint for dialectica-kahneman-solomon-mcp."""
    _ = argv
    return serve_stdio()


if __name__ == "__main__":
    sys.exit(main())

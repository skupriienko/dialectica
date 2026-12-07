"""Integration tests for CLI commands and MCP 2026-07-28 stdio JSON-RPC 2.0 server."""

from __future__ import annotations

import io
import json

from dialectica_kahneman_solomon.cli import main as cli_main
from dialectica_kahneman_solomon.mcp_server import MCP_PROTOCOL_VERSION, serve_stdio


def test_cli_end_to_end(capsys: object) -> None:
    assert cli_main(["selftest", "--json"]) == 0
    assert cli_main(["version", "--json"]) == 0
    assert cli_main(["dialectica", "--thesis", "Fast", "--antithesis", "Safe", "--json"]) == 0
    assert cli_main(["kahneman", "We already spent $10k", "--json"]) == 0
    assert cli_main(["solomon", "I need my coffee", "--name", "Sam", "--json"]) == 0
    assert cli_main(["popper", "Caching reduces latency by 20% under 100 RPS", "--json"]) == 0
    assert cli_main(["popper", "always true by definition"]) == 1

    captured = capsys.readouterr()  # type: ignore[attr-defined]
    assert '"ok": true' in captured.out
    assert "Sam" in captured.out


def test_mcp_stdio_protocol_and_all_tools() -> None:
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": MCP_PROTOCOL_VERSION}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {"name": "dialectica_synthesize", "arguments": {"thesis": "A", "antithesis": "B"}},
        },
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {"name": "kahneman_scan_biases", "arguments": {"text": "already spent"}},
        },
        {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call",
            "params": {"name": "solomon_illeism_reframe", "arguments": {"text": "I am ready", "observer_name": "Kai"}},
        },
        {
            "jsonrpc": "2.0",
            "id": 6,
            "method": "tools/call",
            "params": {
                "name": "popper_compile_falsifier",
                "arguments": {"claim": "Batching reduces latency by 30% under 200 RPS"},
            },
        },
    ]
    stdin_buf = io.BytesIO(b"".join((json.dumps(r) + "\n").encode("utf-8") for r in requests))
    stdout_buf = io.BytesIO()

    assert serve_stdio(stdin=stdin_buf, stdout=stdout_buf) == 0

    responses = [json.loads(line) for line in stdout_buf.getvalue().decode("utf-8").splitlines() if line.strip()]
    assert len(responses) == 6
    assert responses[0]["result"]["protocolVersion"] == MCP_PROTOCOL_VERSION
    assert len(responses[1]["result"]["tools"]) >= 4
    for tool_resp in responses[2:]:
        assert tool_resp["result"]["isError"] is False

"""Fuzz tests for cognitive analyzers and MCP 4 MiB stdio guard."""

from __future__ import annotations

import random

from dialectica_kahneman_solomon import (
    compile_popper_falsifier,
    reframe_solomon_illeism,
    scan_kahneman_biases,
    synthesize_dialectica,
)
from dialectica_kahneman_solomon.mcp_server import MAX_MESSAGE_BYTES, handle_raw_line


def test_fuzz_cognitive_engines_never_raise() -> None:
    rng = random.Random(36)  # noqa: S311
    words = ["I", "my", "always", "never", "latency", "25%", "already", "spent", "test", "ms", ""]
    for _ in range(80):
        txt = " ".join(rng.choice(words) for _ in range(rng.randint(0, 15)))
        assert 0.0 <= synthesize_dialectica(txt, txt).balanced_score <= 1.0
        assert 0.0 <= scan_kahneman_biases(txt).system1_risk_score <= 1.0
        assert reframe_solomon_illeism(txt).pronoun_shifts >= 0
        assert 0.0 <= compile_popper_falsifier(txt).falsifiability_score <= 1.0


def test_fuzz_mcp_4mib_guard_and_bad_json() -> None:
    oversized = b'{"jsonrpc":"2.0","id":1,"method":"ping","params":{"pad":"' + (b"x" * MAX_MESSAGE_BYTES) + b'"}}\n'
    resp = handle_raw_line(oversized)
    assert resp is not None
    assert b"-32600" in resp

    for bad in (b"{broken\n", b"\xff\xfe\n", b"[1,2]\n", b'{"jsonrpc":"1.0"}\n'):
        out = handle_raw_line(bad)
        assert out is not None
        assert b'"error"' in out

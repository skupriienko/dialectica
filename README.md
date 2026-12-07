# dialectica-kahneman-solomon

[![CI](https://github.com/skupriienko/dialectica-kahneman-solomon/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/dialectica-kahneman-solomon/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-brightgreen.svg) ![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-purple.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-teal.svg)](https://skupriienko.github.io/#ai-lab)

Zero-dependency Hegelian Dialectica & CBT distortion deconstructor, Kahneman System-1 bias filter, Solomon's illeism mirror, and Popper's falsifier.

## Why It Exists

Single-pass LLM reasoning and human judgment both suffer from sycophancy, confirmation bias, and unfalsifiable claims. `dialectica-kahneman-solomon` enforces structured adversarial synthesis before commitments are made.

## First-Principles Architecture

- **Hegelian Dialectica & CBT Deconstructor (`engine.py`)**: Generates thesis-antithesis-synthesis critiques (`synthesize_dialectica`) while flagging cognitive distortions.
- **Kahneman System-1 Bias Filter**: Scans narratives for fast-thinking heuristics (`scan_kahneman_biases`) returning typed `BiasFinding` and `KahnemanScanResult` models.
- **Solomon's Illeism Mirror**: Reframes first-person dilemmas into third-person perspective (`reframe_solomon_illeism`) to reduce ego-defensive bias.
- **Popper's Falsifier Compiler**: Compiles hypotheses into explicit falsification tests (`compile_popper_falsifier`).

## Installation

```bash
pip install "git+https://github.com/skupriienko/dialectica-kahneman-solomon.git"
```

## CLI Quickstart

Available subcommands: `dialectica`, `kahneman`, `popper`, `selftest`, `solomon`, `version`

```bash
dialectica-kahneman-solomon --help
dialectica-kahneman-solomon dialectica --help
```

## Python API Quickstart

```python
from dialectica_kahneman_solomon import synthesize_dialectica, compile_popper_falsifier

res = synthesize_dialectica("Microservices will automatically speed up our 4-person team.")
print(res)
```

## MCP Server Configuration

Expose this toolkit over stdio JSON-RPC 2.0 (`MCP 2026-07-28`) via `dialectica-kahneman-solomon-mcp`.

Available MCP tools: `dialectica_synthesize`, `kahneman_scan_biases`, `solomon_illeism_reframe`, `popper_compile_falsifier`

```json
{
  "mcpServers": {
    "dialectica-kahneman-solomon": {
      "command": "dialectica-kahneman-solomon-mcp",
      "args": []
    }
  }
}
```

## License

Licensed under the **Apache-2.0** License. See [LICENSE](LICENSE) for full details.

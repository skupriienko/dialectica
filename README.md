# dialectica

![Version](https://img.shields.io/badge/version-1.0.1-blue.svg) [![CI](https://github.com/skupriienko/dialectica/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/dialectica/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg)


`dialectica` is a deterministic, zero-runtime-dependency local verification engine with CLI and stdio MCP interfaces.

## The Problem: System-1 Bias & Unfalsifiable Claims

High-stakes engineering and product proposals often fail due to System-1 confirmation bias, first-person framing lock-in, and unfalsifiable claims. `dialectica` applies Hegelian thesis/antithesis synthesis, Kahneman bias scanning, Solomon third-person illeism reframing, and Popperian falsifier compilation.

## Installation

```bash
pip install -e . --no-build-isolation --no-deps
```

## Quickstart

See below for `dialectica` details and runnable verification examples.


### Python API (`examples/quickstart.py`)

```python
"""Quickstart example for dialectica."""

from dialectica import (
    compile_popper_falsifier,
    reframe_solomon_illeism,
    scan_kahneman_biases,
    synthesize_dialectica,
)


def main() -> None:
    bias = scan_kahneman_biases("We always fail at migrations and everyone knows it.")
    assert bias.system1_risk_score >= 0.0

    solomon = reframe_solomon_illeism("I am worried I will miss the deadline.", observer_name="Alex")
    assert solomon.pronoun_shifts >= 1

    popper = compile_popper_falsifier("Caching reduces p99 latency by 40% under 100 RPS.")
    assert popper.falsifiable is True

    syn = synthesize_dialectica(
        thesis="Ship fast to learn from users.",
        antithesis="Harden invariants before release.",
    )
    assert syn.synthesis
    print("dialectica quickstart passed:", popper.falsifiable, syn.balanced_score)


if __name__ == "__main__":
    main()
```

Run the verified example:

```bash
python examples/quickstart.py
```

### CLI

```bash
dialectica --help
```

Available subcommands: `dialectica`, `kahneman`, `solomon`, `popper`, `selftest`, `version`

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "dialectica": {
      "command": "dialectica-mcp",
      "args": []
    }
  }
}
```

## Technical Architecture & Specialist Reference

Full technical specification: [docs/spec.md](docs/spec.md)

- `engine.py` — `synthesize_dialectica`, `scan_kahneman_biases`, `reframe_solomon_illeism`, `compile_popper_falsifier`.
- `models.py` — `DialecticaResult`, `KahnemanScanResult`, `SolomonMirrorResult`, `PopperFalsifierResult`, `BiasFinding`.

### Verification

```bash
pytest -q
```

## Competitive Comparison Matrix


| Capability | Ad-Hoc Scripts / Prompts | General Agent Frameworks | `dialectica` |
| :--- | :--- | :--- | :--- |
| Deterministic Offline Execution | Inconsistent | Often non-deterministic | Yes (local-first, repeatable) |
| Runtime Dependencies | Varies | Heavy SDK / LLM stacks | Zero external runtime deps |
| CI/CD Exit-Code Gate | Manual | Custom glue required | Built-in CLI + JSON output |
| Stdio MCP Integration | None | Adapter required | Native stdio JSON-RPC |
| Auditability & Spec Traceability | Low | Opaque | Explicit rules & FMEA docs |


## When NOT to Use

Do not use `dialectica` as a clinical mental-health tool or as a replacement for empirical load testing and production telemetry.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Licensed under **Apache-2.0**. See [LICENSE](LICENSE) for details.

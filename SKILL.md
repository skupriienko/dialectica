---
name: dialectica-kahneman-solomon
description: Zero-dependency Hegelian Dialectica & CBT cognitive distortion deconstructor, Kahneman System-1 bias filter, Solomon's Illeism mirror, and Popper's falsifier with CLI and MCP 2026-07-28 stdio server.
---

# `dialectica-kahneman-solomon`

Epistemic & cognitive reasoning toolkit (OSS Apache-2.0) combining Dialectica/CBT, Kahneman Filter, Solomon's Mirror (Illeism), and Popper's Falsifier.

## CLI Usage

```bash
dialectica-kahneman-solomon dialectica --thesis "..." --antithesis "..." --json
dialectica-kahneman-solomon kahneman "We already spent $50k so we must continue" --json
dialectica-kahneman-solomon solomon --name "Alex" "I am overwhelmed because my launch failed" --json
dialectica-kahneman-solomon popper "Caching reduces p99 latency by 40% under 1k RPS" --json
dialectica-kahneman-solomon selftest --json
dialectica-kahneman-solomon version --json
```

## MCP Server (`2026-07-28` stdio JSON-RPC 2.0)

Start via `dialectica-kahneman-solomon-mcp` (4 MiB frame guard). Exposed tools:
- `dialectica_synthesize`: Deconstruct CBT distortions and synthesize Thesis + Antithesis.
- `kahneman_scan_biases`: Scan text for System-1 anchoring, framing, and sunk-cost fallacies.
- `solomon_illeism_reframe`: Reframe 1st-person narrative into 3rd-person Illeism perspective.
- `popper_compile_falsifier`: Compile a claim into a falsifiable hypothesis and refutation test.

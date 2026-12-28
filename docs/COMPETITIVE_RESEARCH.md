# dialectica — Competitive Research

## Executive Summary

Computational argumentation and debate-analysis tools generally fall into two clusters: **formal argumentation solvers** (**PyArg**, **ConArg**) built on Dung's abstract frameworks and **ASPIC+**, and **visual argument-mapping platforms** (**Kialo**, **Debategraph**, **Argunet**, **Rationale**).

None of these tools target **zero-dependency, deterministic cognitive-debiasing** for everyday engineering proposals and AI agent loops. `dialectica` (`v1.0.2`) fills that niche by combining **Kahneman System-1 bias scanning**, **Solomon third-person illeism reframing**, **Popperian falsifier compilation**, and **Hegelian thesis/antithesis synthesis** inside a pure-stdlib Python CLI and stdio MCP server.

## Key Research Findings

1. **Formal Argumentation Solvers Target Dung & ASPIC+ Semantics**: **PyArg** (`DaphneOdekerken/PyArg`) evaluates Dung's abstract argumentation, ASPIC+, and ABA with explanation functions, while **ConArg** encodes weighted argumentation frameworks as constraint satisfaction problems in C++ / Gecode (https://github.com/DaphneOdekerken/PyArg, https://www.dmi.unipg.it/conarg/).
2. **Visual Argument Mapping Optimizes Human Pedagogy & Policy Debates**: **Kialo** organizes collaborative pro/con trees for education and public debates, **Debategraph** maps policy networks, **Argunet** reconstructs premise-conclusion logic for philosophers, and **Rationale** provides color-coded box-and-arrow critical-thinking scaffolding (https://www.kialo.com/, https://debategraph.org/, https://www.argunet.org/).
3. **LLM Debates Need Anti-Strawmanning & Steelmanning Guardrails**: Recent arXiv research notes that naive multi-agent LLM debates tend to create weak strawman counter-arguments unless guided by explicit dialectical structure and theory-grounded prompts (https://arxiv.org/abs/2305.14325).
4. **Bridging Natural Language and Formal Logic Remains Hard**: Recent computational argumentation benchmarks show pure zero-shot LLM prompting struggles with dialectical consistency and graph semantics without explicit structural rules or step-by-step verification (https://arxiv.org/abs/2406.00001).
5. **Psychological Distancing (Illeism) Reduces Egocentric Bias**: The Solomon's Paradox literature motivates third-person self-talk (`reframe_solomon_illeism`) as a lightweight framing intervention for high-stakes decision memos.
6. **Zero-Dependency Local Tools Fit CI & Agent Loops**: Running `dialectica` offline in Python 3.11+ stdlib avoids cloud uploads of sensitive engineering post-mortems and keeps agent self-critique deterministic.

## Competitor Profiles

### 1. PyArg (`python-argumentation`)
- **Category**: Open-source Python abstract & structured argumentation solver (https://github.com/DaphneOdekerken/PyArg).
- **Strengths**: Evaluates Dung AF, ASPIC+, and ABA under grounded, preferred, stable, and complete semantics with Argumentative XAI explanations.
- **Limitations**: Designed for formal logic semantics rather than Kahneman bias scanning, Solomon illeism reframing, or Popperian falsifier checks.

### 2. ConArg (Argumentation with Constraints)
- **Category**: Open-source C++ / Gecode constraint-based argumentation solver (https://www.dmi.unipg.it/conarg/).
- **Strengths**: High-performance solving of large Dung and Weighted Argumentation Frameworks (WAFs), regularly benchmarked at ICCMA.
- **Limitations**: Heavy C++/Gecode stack; focuses on extension enumeration rather than natural-language claim debiasing or MCP exposure.

### 3. Kialo (and Kialo Edu)
- **Category**: Web-based collaborative pro/con argument-mapping platform (https://www.kialo.com/).
- **Strengths**: Minimalist hierarchical pro/con trees, impact voting, and classroom workflows ideal for multi-participant discussions.
- **Limitations**: Cloud web app with no offline Python SDK, CI gate, or stdio MCP server.

### 4. Debategraph
- **Category**: Web-based spatial policy-debate visualization network (https://debategraph.org/).
- **Strengths**: Maps complex macro-policy ecosystems and cross-linked stakeholder viewpoints in a wiki-style graph.
- **Limitations**: Visual wiki platform rather than a deterministic local engineering verification tool.

### 5. Argunet
- **Category**: Open-source formal-logic argument mapping desktop/server tool (https://www.argunet.org/).
- **Strengths**: Detailed premise-conclusion reconstruction distinguishing co-premises, intermediate conclusions, and targeted premise attacks.
- **Limitations**: Built for academic philosophy and scholarly text reconstruction rather than automated CLI/MCP checks.

### 6. Rationale
- **Category**: Educational critical-thinking box-and-arrow software (https://www.rationaleonline.com/).
- **Strengths**: Color-coded visual schema developed from the Reason! Project to train informal reasoning skills.
- **Limitations**: Interactive pedagogical desktop/web software without headless automation or MCP integration.

## Multi-Dimensional Comparison Matrix

| Dimension | `dialectica` | PyArg | ConArg | Kialo | Argunet | Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Primary Job** | Cognitive debiasing & falsifiers | Formal Dung/ASPIC+ | Constraint AF solver | Collaborative debate tree | Premise-conclusion map | Critical-thinking UI |
| **Kahneman System-1 Scan** | Built-in (`engine.py`) | No | No | No | No | No |
| **Solomon Illeism Reframe** | Built-in (`engine.py`) | No | No | No | No | No |
| **Popperian Falsifier Check** | Built-in (`engine.py`) | No | No | No | No | No |
| **Formal Dung / ASPIC+ Semantics** | No | Yes | Yes (incl. WAF) | No | Partial | No |
| **Visual Collaborative UI** | No (CLI / MCP) | Web UI | Web UI | Excellent | Desktop / server | Excellent |
| **Runtime Dependencies** | `0` (pure stdlib) | Python pkgs | C++ / Gecode | Web SaaS | Java / desktop | Commercial web |
| **Stdio MCP Server** | Built-in (`dialectica-mcp`) | None | None | None | None | None |
| **Offline / Zero Egress** | Yes | Yes | Yes | No (cloud) | Yes | No (web) |
| **License / Cost** | Apache-2.0 | Open source | Open source | Free / Edu | Open source | Commercial |

## Architectural Differentiators

- **Four-Lens Synthesis in One Pure-Stdlib Package**: Combines System-1 bias scanning, third-person illeism, Popperian falsifiability, and Hegelian synthesis without external dependencies.
- **Deterministic & Agent-Ready**: Exposes `dialectica-mcp` over stdio JSON-RPC 2.0 so coding and planning agents can run repeatable self-checks before presenting recommendations.
- **No External Data Egress**: Internal incident reviews and architectural disagreements remain strictly local.

## When Competitors Are Strictly Superior

- Choose **PyArg** when you need **formal ASPIC+, ABA, or Dung semantics** with argumentative XAI explanations.
- Choose **ConArg** when solving **large, weighted abstract argumentation graphs** using C++ constraint programming (Gecode).
- Choose **Kialo** when facilitating **collaborative multi-user debates** or classroom discussions online.
- Choose **Debategraph** when mapping **macro-level public policy ecosystems** visually across many stakeholders.
- Choose **Argunet** when performing **academic philosophical reconstruction** of co-premises and hidden assumptions.
- Choose **Rationale** when **teaching informal critical thinking** interactively with color-coded box-and-arrow diagrams.

## Evaluation Methodology

Each tool was evaluated on documented upstream capabilities: cognitive-bias scanning, formal argumentation semantics, visual collaboration, runtime footprint, and MCP integration. No synthetic latency benchmarks against external hosted platforms are claimed.

## Deep-Dive Trade-Offs: Reasoning Hygiene vs. Formal Semantics

1. **Fast Pre-Review Hygiene vs. Full Logic Solvers**: `dialectica` trades formal ASP/CSP extension enumeration for instant, readable feedback on everyday prose claims.
2. **Deterministic Rules vs. LLM Debate**: Rule-based bias and falsifier checks are repeatable, free, and immune to sycophantic hallucination.

## Maintenance & Update Cadence

- **Quarterly**: Re-verify upstream links and features for PyArg, ConArg, Kialo, Debategraph, Argunet, and Rationale.
- **Per Release**: Re-run `pytest -q --repos dialectica` alongside `pytest -v --strict-markers`.

## Frequently Asked Questions (FAQ)

**Q: Is `dialectica` a clinical mental-health tool?**
No. It is an engineering and decision-hygiene utility, not a therapeutic or diagnostic product.

**Q: Does it replace formal argumentation solvers like PyArg or ConArg?**
No. Use PyArg or ConArg when you need formal Dung/ASPIC+ extensions; use `dialectica` for deterministic bias scanning, illeism reframing, and falsifier compilation.

## Summary Recommendation

- **Deterministic Proposal Debiasing & MCP**: Adopt `dialectica` (`pip install -e .`).
- **Formal Argumentation Semantics**: Use **PyArg** or **ConArg**.
- **Visual Collaborative Debates**: Use **Kialo**, **Debategraph**, **Argunet**, or **Rationale**.

## Sources & References

1. PyArg (`python-argumentation`): https://github.com/DaphneOdekerken/PyArg
2. ConArg (Argumentation with Constraints): https://www.dmi.unipg.it/conarg/
3. Kialo — Structured Argument Mapping: https://www.kialo.com/
4. Debategraph: https://debategraph.org/
5. Argunet — Open-Source Argument Mapping: https://www.argunet.org/
6. Rationale — Critical Thinking Software: https://www.rationaleonline.com/
7. Improving Factuality and Reasoning in LLMs through Multiagent Debate (arXiv): https://arxiv.org/abs/2305.14325
8. Model Context Protocol (MCP) Specification: https://modelcontextprotocol.io/specification/

*Maintained in `skupriienko/dialectica` under Apache-2.0.*

## Glossary

- **ABA**: Assumption-Based Argumentation supported by formal solvers such as PyArg.
- **ASPIC+**: Structured argumentation framework with strict and defeasible rules.
- **Dung AF**: Abstract Argumentation Framework representing arguments as nodes and attacks as directed edges.
- **ICCMA**: International Competition on Computational Models of Argumentation.
- **Illeism**: Third-person self-reference used in `reframe_solomon_illeism()` to reduce egocentric bias.
- **Steelmanning**: Strengthening an opposing viewpoint to its most charitable form before evaluating it.

*Last verified against upstream documentation in 2026.*

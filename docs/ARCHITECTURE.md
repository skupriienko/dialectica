# dialectica — Architecture

## 1. Architectural Overview

`dialectica` (`v1.0.2`) is a zero-runtime-dependency, deterministic cognitive-debiasing and dialectical synthesis engine built solely on Python 3.11+ standard library modules (`dependencies = []`). It operationalizes four structured reasoning lenses—**Hegelian thesis/antithesis synthesis**, **Kahneman System-1 bias scanning**, **Solomon third-person illeism reframing**, and **Popperian falsifier compilation**—behind a typed Python API, CLI (`dialectica`), and stdio JSON-RPC 2.0 MCP server (`dialectica-mcp`).

Every operation executes locally with zero network calls, zero LLM API keys, and zero persistent database state, making it suitable for CI gates, ADR pre-reviews, and agent self-critique loops.

## 2. Processing Pipeline Diagram

```text
+-----------------------------------------------------------------------------+
|                        dialectica (Python 3.11+ stdlib)                     |
|                                                                             |
|  Raw Claim / Thesis & Antithesis / First-Person Engineering Note            |
|                                     |                                       |
|                                     v                                       |
|  [models.py]  Typed Inputs & Result Dataclasses                             |
|               (DialecticaResult, KahnemanScanResult, SolomonMirrorResult,   |
|                PopperFalsifierResult, BiasFinding)                          |
|                                     |                                       |
|         +---------------------------+---------------------------+           |
|         v                           v                           v           |
|  [engine.py]                 [engine.py]                 [engine.py]        |
|  scan_kahneman_biases()      reframe_solomon_illeism()   compile_popper_    |
|  - Confirmation / absolute   - Shifts 1st->3rd person    falsifier()        |
|  - system1_risk_score        - Counts pronoun_shifts     - Testable metric  |
|                                                            & threshold check|
|         |                           |                           |           |
|         +---------------------------+---------------------------+           |
|                                     v                                       |
|  [engine.py]  synthesize_dialectica(thesis, antithesis)                     |
|               -> balanced_score & integrated synthesis                      |
|                                     |                                       |
|         +---------------------------+---------------------------+           |
|         v                                                       v           |
|  [cli.py]  dialectica | kahneman | solomon |             [mcp_server.py]    |
|            popper | selftest | version                    stdio JSON-RPC    |
+-----------------------------------------------------------------------------+
```

## 3. Source Module Map (`src/dialectica/`)

| Module | Primary Responsibility | Key Contracts / Guarantees |
| :--- | :--- | :--- |
| `__init__.py` | Public Python SDK exports | Typed (`py.typed`), clean public surface |
| `models.py` | Dataclasses for scan, reframe, falsifier, and synthesis results | JSON-serializable structured outputs |
| `engine.py` | `synthesize_dialectica`, `scan_kahneman_biases`, `reframe_solomon_illeism`, `compile_popper_falsifier` | Pure deterministic functions; zero side effects |
| `cli.py` | CLI entrypoint (`dialectica`) | `dialectica`, `kahneman`, `solomon`, `popper`, `selftest`, `version` |
| `mcp_server.py` | Stdio JSON-RPC 2.0 MCP server (`dialectica-mcp`) | Bounded stdio framing; no stdout log leakage |

## 4. The Four Reasoning Lenses

1. **Kahneman System-1 Bias Scanner (`scan_kahneman_biases`)**: Detects absolutist phrasing (`always`, `everyone knows`), overconfidence, and framing shortcuts, producing a `system1_risk_score` and typed `BiasFinding` entries.
2. **Solomon Third-Person Illeism (`reframe_solomon_illeism`)**: Applies psychological distancing (Solomon's Paradox) by shifting first-person pronouns to an explicit `observer_name`, reporting `pronoun_shifts`.
3. **Popperian Falsifier Compiler (`compile_popper_falsifier`)**: Audits claims for measurable thresholds and conditions under which they could be refuted (`falsifiable: bool`).
4. **Hegelian Synthesis (`synthesize_dialectica`)**: Combines opposing `thesis` and `antithesis` statements into a balanced synthesis with a deterministic `balanced_score`.

## 5. Core Design Invariants

1. **Zero Runtime Dependencies**: `pyproject.toml` declares `dependencies = []` — runs on Python 3.11+ stdlib alone.
2. **Strict Typing & Security Linting**: Configured with `mypy --strict`, `ruff` (including `S` bandit rules), and `mutmut` on `src/dialectica`.
3. **Deterministic Outputs**: Identical text inputs always yield identical findings, pronoun-shift counts, and scores.
4. **Local-Only Privacy**: Sensitive internal post-mortems and engineering disputes never leave the local machine.

## 6. AIAG-VDA FMEA (Failure Mode and Effects Analysis)

| ID | Failure Mode | Potential Effect | S | O | D | RPN | Mitigation & Control |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| F1 | Metaphorical absolutism in prose | Minor false-positive `BiasFinding` | 3 | 3 | 2 | 18 | Risk score weighted; meant for review prompts, not blind blocking |
| F2 | First-person pronoun inside quoted text | Unintended shift inside verbatim quote | 4 | 3 | 2 | 24 | Documented lexical reframing scope in `reframe_solomon_illeism` |
| F3 | Claim without numeric/verifiable criteria | Correctly flagged `falsifiable=False` | 5 | 2 | 1 | 10 | Explicit falsifier feedback prompts concrete metrics |
| F4 | Empty thesis or antithesis string | Degenerate synthesis output | 4 | 2 | 1 | 8 | Typed input validation in `engine.py` |
| F5 | Clinical misuse for mental health | Inappropriate reliance outside scope | 9 | 1 | 2 | 18 | Explicit non-goal under `When NOT to Use` |
| F6 | Mistaking falsifier check for load testing | Unverified performance claim shipped | 7 | 2 | 2 | 28 | Explicit non-goal: does not replace empirical telemetry |

## 7. CLI & MCP Integration Surface

- **Bias Check**: `dialectica kahneman --help` scans proposals for System-1 framing risks.
- **Third-Person Reframe**: `dialectica solomon --help` applies psychological distancing with a named observer.
- **Falsifier Audit**: `dialectica popper --help` checks whether claims are empirically refutable.
- **Synthesis**: `dialectica dialectica --help` balances competing thesis/antithesis positions.
- **Health Check**: `dialectica selftest` verifies runtime integrity.
- **Agent Integration**: Configure `dialectica-mcp` in stdio MCP clients to let agents self-check proposals for confirmation bias.

## 8. Verification & Quality Gates

- **Test Suite**: `pytest -v --strict-markers`
- **Lint & Security**: `ruff check` (`E`, `F`, `W`, `I`, `UP`, `B`, `SIM`, `S`)
- **Strict Typing**: `mypy --strict`
- **Mutation Testing**: `mutmut` targeting `src/dialectica`
- **Runnable Example**: `python examples/quickstart.py`
- **Related Docs**: `docs/spec.md`, `docs/COMPETITIVE_RESEARCH.md`

## 9. Scope Boundaries

`dialectica` is a **deterministic reasoning-hygiene tool**. It is not a clinical mental-health tool, not a formal Dung/ASPIC+ theorem prover, and not a substitute for empirical load testing or production telemetry.

## 10. Glossary

- **System-1 Bias**: Fast, intuitive cognitive shortcuts prone to confirmation bias and overconfidence.
- **Illeism**: Referring to oneself in the third person to create psychological distance (Solomon's Paradox).
- **Falsifiability**: Popperian criterion requiring a claim to specify observable conditions that could refute it.
- **Thesis / Antithesis / Synthesis**: Hegelian triad balancing competing engineering imperatives.

*Verified for `dialectica` `v1.0.2` (`Apache-2.0`).*

## 11. Operational Notes

- Run `python examples/quickstart.py` to verify all four lenses end to end.
- Use `dialectica --help` for full CLI flags and JSON output formatting.
- Pair with formal Dung/ASPIC+ solvers when extension semantics over large attack graphs are needed.

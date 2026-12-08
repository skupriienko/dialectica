# dialectica Technical Specification

**Package:** `dialectica` (`dialectica`) · **Version:** `1.0.1`

## Problem Statement

Engineering and product decisions suffer from System-1 cognitive biases, first-person framing lock-in, and unfalsifiable claims.

## Architecture & Modules

- `engine.py` — `synthesize_dialectica`, `scan_kahneman_biases`, `reframe_solomon_illeism`, `compile_popper_falsifier`.
- `models.py` — `DialecticaResult`, `KahnemanScanResult`, `SolomonMirrorResult`, `PopperFalsifierResult`, `BiasFinding`.

## Invariants & Verification

- Popperian falsifier flags claims lacking measurable refutation conditions.
- All analyses are deterministic, offline, and zero-dependency.

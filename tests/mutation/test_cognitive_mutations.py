"""Mutation tests verifying injecting biases/unfalsifiable markers flips outcomes."""

from __future__ import annotations

import pytest

from dialectica_kahneman_solomon import (
    compile_popper_falsifier,
    scan_kahneman_biases,
    synthesize_dialectica,
)


def test_mutation_injecting_cbt_distortion_lowers_balance() -> None:
    clean = synthesize_dialectica("Option A is faster", "Option B is safer")
    distorted = synthesize_dialectica("Option A is always a disaster", "Option B must never run")
    assert distorted.balanced_score < clean.balanced_score


@pytest.mark.parametrize(
    ("phrase", "expected_code"),
    [
        ("already spent", "SUNK_COST"),
        ("initial quote", "ANCHORING"),
        ("99% safe", "FRAMING"),
        ("just saw", "AVAILABILITY_BIAS"),
    ],
)
def test_mutation_kahneman_bias_injection_detected(phrase: str, expected_code: str) -> None:
    base = "We should evaluate the proposal on expected return."
    assert scan_kahneman_biases(base).system1_risk_score == 0.0
    mutated = f"{base} Notice {phrase}."
    res = scan_kahneman_biases(mutated)
    assert res.system1_risk_score > 0.0
    assert any(f.code == expected_code for f in res.findings)


def test_mutation_popper_unfalsifiable_marker_flips_falsifiable() -> None:
    base = "Index compression reduces disk usage by 25% under 10 GB datasets"
    assert compile_popper_falsifier(base).falsifiable is True
    mutated = f"{base} by definition"
    assert compile_popper_falsifier(mutated).falsifiable is False

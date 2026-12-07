"""Unit tests for Dialectica/CBT, Kahneman Filter, Solomon's Mirror, and Popper's Falsifier."""

from __future__ import annotations

from dialectica_kahneman_solomon import (
    compile_popper_falsifier,
    reframe_solomon_illeism,
    scan_kahneman_biases,
    synthesize_dialectica,
)


def test_dialectica_cbt_deconstruction() -> None:
    res = synthesize_dialectica("This deployment will always be a disaster", "Staged rollouts bound blast radius")
    codes = {d.code for d in res.distortions}
    assert "ALL_OR_NOTHING" in codes
    assert "CATASTROPHIZING" in codes
    assert res.balanced_score < 1.0
    assert "synthesis" in res.synthesis.lower()


def test_kahneman_system1_scan() -> None:
    res = scan_kahneman_biases("We already spent $100k and everyone knows the initial quote is the baseline")
    codes = {f.code for f in res.findings}
    assert "SUNK_COST" in codes
    assert "ANCHORING" in codes
    assert res.system1_risk_score >= 0.5


def test_solomon_illeism_reframe() -> None:
    res = reframe_solomon_illeism("I am worried that my team blames me.", observer_name="Elena")
    assert "Elena is worried" in res.distanced_text
    assert "Elena's team" in res.distanced_text
    assert "blames Elena" in res.distanced_text
    assert res.pronoun_shifts >= 3


def test_popper_falsifier() -> None:
    good = compile_popper_falsifier("Adding an L1 cache reduces p99 latency by 35% under 500 RPS")
    assert good.falsifiable is True
    assert good.falsifiability_score >= 0.5

    bad = compile_popper_falsifier("This architecture is always true by definition and somehow works")
    assert bad.falsifiable is False
    assert "CIRCULAR_TAUTOLOGY" in bad.unfalsifiable_markers

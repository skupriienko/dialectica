"""Property-based tests for cognitive score bounds and Illeism pronoun invariance."""

from __future__ import annotations

from dialectica_kahneman_solomon import (
    compile_popper_falsifier,
    reframe_solomon_illeism,
    scan_kahneman_biases,
    synthesize_dialectica,
)


def test_property_scores_bounded_zero_to_one() -> None:
    for txt in (
        "",
        "Neutral factual observation about latency at 12ms.",
        "Always never disaster must already spent initial quote 99% safe just saw",
    ):
        d = synthesize_dialectica(txt, txt)
        k = scan_kahneman_biases(txt)
        p = compile_popper_falsifier(txt)
        assert 0.0 <= d.balanced_score <= 1.0
        assert 0.0 <= k.system1_risk_score <= 1.0
        assert 0.0 <= p.falsifiability_score <= 1.0


def test_property_solomon_removes_first_person_pronouns() -> None:
    samples = [
        "I think my plan helps me.",
        "I'm sure I have done my best for myself.",
    ]
    for s in samples:
        res = reframe_solomon_illeism(s, observer_name="Marcus")
        assert "Marcus" in res.distanced_text
        assert res.pronoun_shifts >= 2

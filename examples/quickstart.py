"""Quickstart example for dialectica."""

from dialectica import (
    compile_popper_falsifier,
    reframe_solomon_illeism,
    scan_kahneman_biases,
    synthesize_dialectica,
)


def main() -> None:
    bias = scan_kahneman_biases("We always fail at migrations and everyone knows it.")
    assert bias.system1_risk_score >= 0.0  # noqa: S101

    solomon = reframe_solomon_illeism("I am worried I will miss the deadline.", observer_name="Alex")
    assert solomon.pronoun_shifts >= 1  # noqa: S101

    popper = compile_popper_falsifier("Caching reduces p99 latency by 40% under 100 RPS.")
    assert popper.falsifiable is True  # noqa: S101

    syn = synthesize_dialectica(
        thesis="Ship fast to learn from users.",
        antithesis="Harden invariants before release.",
    )
    assert syn.synthesis  # noqa: S101
    print("dialectica quickstart passed:", popper.falsifiable, syn.balanced_score)


if __name__ == "__main__":
    main()

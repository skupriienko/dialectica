"""CLI entrypoint for dialectica-kahneman-solomon."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any

from .engine import (
    compile_popper_falsifier,
    reframe_solomon_illeism,
    scan_kahneman_biases,
    synthesize_dialectica,
)

VERSION = "1.0.0"


def _run_selftest() -> dict[str, Any]:
    d = synthesize_dialectica("This will always fail", "We can test in staging first")
    k = scan_kahneman_biases("We already spent $50k so we cannot stop")
    s = reframe_solomon_illeism("I am worried about my release", observer_name="Alex")
    p = compile_popper_falsifier("Caching reduces p99 latency by 40% under 1000 RPS")
    all_ok = (
        len(d.distortions) >= 1
        and k.system1_risk_score > 0
        and s.pronoun_shifts >= 2
        and p.falsifiable is True
    )
    return {
        "ok": all_ok,
        "checks": {
            "dialectica_cbt": len(d.distortions) >= 1,
            "kahneman_sunk_cost": k.system1_risk_score > 0,
            "solomon_illeism": s.pronoun_shifts >= 2,
            "popper_falsifiable": p.falsifiable,
        },
        "version": VERSION,
    }


def main(argv: list[str] | None = None) -> int:
    """Run the Dialectica-Kahneman-Solomon CLI."""
    parser = argparse.ArgumentParser(
        prog="dialectica-kahneman-solomon",
        description="Dialectica/CBT, Kahneman Filter, Solomon's Illeism Mirror & Popper's Falsifier",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_dia = sub.add_parser("dialectica", help="Deconstruct CBT distortions and synthesize Thesis/Antithesis")
    p_dia.add_argument("--thesis", required=True, type=str)
    p_dia.add_argument("--antithesis", required=True, type=str)
    p_dia.add_argument("--json", action="store_true")

    p_kah = sub.add_parser("kahneman", help="Scan text for Kahneman System-1 biases")
    p_kah.add_argument("text", type=str)
    p_kah.add_argument("--json", action="store_true")

    p_sol = sub.add_parser("solomon", help="Reframe 1st-person narrative into 3rd-person Illeism")
    p_sol.add_argument("text", type=str)
    p_sol.add_argument("--name", type=str, default="Observer")
    p_sol.add_argument("--json", action="store_true")

    p_pop = sub.add_parser("popper", help="Compile a claim into a Popperian falsifier")
    p_pop.add_argument("claim", type=str)
    p_pop.add_argument("--json", action="store_true")

    p_st = sub.add_parser("selftest", help="Run built-in deterministic self-test")
    p_st.add_argument("--json", action="store_true")

    p_ver = sub.add_parser("version", help="Show version")
    p_ver.add_argument("--json", action="store_true")

    args = parser.parse_args(argv)

    if args.command == "dialectica":
        print(json.dumps(synthesize_dialectica(args.thesis, args.antithesis).to_dict(), indent=2))
        return 0
    if args.command == "kahneman":
        print(json.dumps(scan_kahneman_biases(args.text).to_dict(), indent=2))
        return 0
    if args.command == "solomon":
        print(json.dumps(reframe_solomon_illeism(args.text, observer_name=args.name).to_dict(), indent=2))
        return 0
    if args.command == "popper":
        res = compile_popper_falsifier(args.claim)
        print(res.to_json(indent=2))
        return 0 if res.falsifiable else 1
    if args.command == "selftest":
        st = _run_selftest()
        print(json.dumps(st, indent=2))
        return 0 if st["ok"] else 1
    if args.command == "version":
        payload = {"name": "dialectica-kahneman-solomon", "version": VERSION, "license": "Apache-2.0"}
        print(json.dumps(payload, indent=2))
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())

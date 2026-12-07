"""Data models for Dialectica, Kahneman Filter, Solomon's Mirror, and Popper's Falsifier."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(slots=True)
class BiasFinding:
    """A detected cognitive distortion or System-1 heuristic bias."""

    code: str
    category: str
    matched_phrase: str
    reframe_hint: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(slots=True)
class DialecticaResult:
    """Result of Hegelian Thesis-Antithesis-Synthesis & CBT deconstruction."""

    thesis: str
    antithesis: str
    synthesis: str
    distortions: list[BiasFinding] = field(default_factory=list)
    balanced_score: float = 0.0

    def to_dict(self) -> dict[str, Any]:
        return {
            "thesis": self.thesis,
            "antithesis": self.antithesis,
            "synthesis": self.synthesis,
            "distortions": [d.to_dict() for d in self.distortions],
            "balanced_score": self.balanced_score,
        }


@dataclass(slots=True)
class KahnemanScanResult:
    """Result of Kahneman System-1 bias scan."""

    text: str
    system1_risk_score: float
    findings: list[BiasFinding] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "text": self.text,
            "system1_risk_score": self.system1_risk_score,
            "findings": [f.to_dict() for f in self.findings],
        }


@dataclass(slots=True)
class SolomonMirrorResult:
    """Result of 3rd-person Illeism self-distancing."""

    observer_name: str
    original_text: str
    distanced_text: str
    pronoun_shifts: int

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(slots=True)
class PopperFalsifierResult:
    """Result of Popperian falsifiability compilation."""

    claim: str
    falsifiable: bool
    falsifiability_score: float
    null_hypothesis: str
    refutation_condition: str
    unfalsifiable_markers: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def to_json(self, indent: int | None = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent)

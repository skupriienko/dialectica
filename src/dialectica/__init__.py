"""Dialectica/CBT, Kahneman System-1 Filter, Solomon's Illeism Mirror & Popper's Falsifier."""

from .engine import (
    compile_popper_falsifier,
    reframe_solomon_illeism,
    scan_kahneman_biases,
    synthesize_dialectica,
)
from .models import (
    BiasFinding,
    DialecticaResult,
    KahnemanScanResult,
    PopperFalsifierResult,
    SolomonMirrorResult,
)

__all__ = [
    "BiasFinding",
    "DialecticaResult",
    "KahnemanScanResult",
    "PopperFalsifierResult",
    "SolomonMirrorResult",
    "compile_popper_falsifier",
    "reframe_solomon_illeism",
    "scan_kahneman_biases",
    "synthesize_dialectica",
]

__version__ = "1.0.1"

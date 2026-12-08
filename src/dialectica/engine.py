"""Core engines: Dialectica/CBT, Kahneman System-1 Filter, Solomon's Illeism Mirror, Popper's Falsifier."""

from __future__ import annotations

import re

from .models import (
    BiasFinding,
    DialecticaResult,
    KahnemanScanResult,
    PopperFalsifierResult,
    SolomonMirrorResult,
)

_CBT_PATTERNS: list[tuple[str, re.Pattern[str], str]] = [
    (
        "ALL_OR_NOTHING",
        re.compile(r"\b(always|never|completely|totally|everybody|nobody|impossible)\b", re.IGNORECASE),
        "Replace absolute quantifiers with calibrated probabilities or frequencies.",
    ),
    (
        "CATASTROPHIZING",
        re.compile(r"\b(disaster|catastrophe|ruined|doomed|fatal|end of the world)\b", re.IGNORECASE),
        "Estimate realistic worst-case, base-case, and recoverable outcomes.",
    ),
    (
        "SHOULD_STATEMENT",
        re.compile(r"\b(must|should|ought to|have to)\b", re.IGNORECASE),
        "Convert rigid 'must/should' rules into testable preferences or constraints.",
    ),
    (
        "EMOTIONAL_REASONING",
        re.compile(r"\b(i feel like it is|feels hopeless|feels certain)\b", re.IGNORECASE),
        "Separate affective state from empirical evidence.",
    ),
]

_KAHNEMAN_PATTERNS: list[tuple[str, re.Pattern[str], str]] = [
    (
        "SUNK_COST",
        re.compile(r"\b(already spent|already invested|too far to stop|wasted so much)\b", re.IGNORECASE),
        "Evaluate only marginal future cost vs. marginal future expected value.",
    ),
    (
        "ANCHORING",
        re.compile(r"\b(initial quote|first number|originally priced|anchor)\b", re.IGNORECASE),
        "Re-derive estimate from independent base rates rather than the initial figure.",
    ),
    (
        "FRAMING",
        re.compile(r"\b(99% safe|only 1% risk|guaranteed win|zero downside)\b", re.IGNORECASE),
        "Inspect both gain and loss frames with absolute counts.",
    ),
    (
        "AVAILABILITY_BIAS",
        re.compile(r"\b(just saw|yesterday it happened|everyone knows|trending)\b", re.IGNORECASE),
        "Check long-run base rates instead of vivid recent anecdotes.",
    ),
]

_UNFALSIFIABLE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("CIRCULAR_TAUTOLOGY", re.compile(r"\b(by definition|always true|cannot be disproven)\b", re.IGNORECASE)),
    ("VAGUE_HEDGING", re.compile(r"\b(somehow|eventually|in some sense|magic|vibrations)\b", re.IGNORECASE)),
    ("POST_HOC_IMMUNITY", re.compile(r"\b(if it fails that proves|unfalsifiable)\b", re.IGNORECASE)),
]

_QUANTIFIABLE_RE = re.compile(
    r"(?:\d+%|\d+(?:\.\d+)?\s*(?:ms|s|x|usd|eur|rps|gb|mb|days|hours)|reduce|increase|under)",
    re.I,
)


def synthesize_dialectica(thesis: str, antithesis: str) -> DialecticaResult:
    """Deconstruct CBT distortions in thesis/antithesis and produce a balanced Hegelian synthesis."""
    distortions: list[BiasFinding] = []
    combined = f"{thesis} {antithesis}"
    for code, pat, hint in _CBT_PATTERNS:
        m = pat.search(combined)
        if m:
            distortions.append(
                BiasFinding(
                    code=code,
                    category="CBT_DISTORTION",
                    matched_phrase=m.group(0),
                    reframe_hint=hint,
                )
            )

    clean_t = thesis.strip().rstrip(".")
    clean_a = antithesis.strip().rstrip(".")
    synthesis = (
        f"While '{clean_t}' highlights one constraint, '{clean_a}' surfaces the counter-risk; "
        "a calibrated synthesis preserves both via bounded, reversible experiments."
    )
    score = max(0.1, round(1.0 - 0.18 * len(distortions), 4))
    return DialecticaResult(
        thesis=thesis,
        antithesis=antithesis,
        synthesis=synthesis,
        distortions=distortions,
        balanced_score=score,
    )


def scan_kahneman_biases(text: str) -> KahnemanScanResult:
    """Scan text for Kahneman System-1 heuristics (sunk cost, anchoring, framing, availability)."""
    findings: list[BiasFinding] = []
    for code, pat, hint in _KAHNEMAN_PATTERNS:
        m = pat.search(text)
        if m:
            findings.append(
                BiasFinding(
                    code=code,
                    category="SYSTEM1_HEURISTIC",
                    matched_phrase=m.group(0),
                    reframe_hint=hint,
                )
            )
    risk = min(1.0, round(0.25 * len(findings), 4))
    return KahnemanScanResult(text=text, system1_risk_score=risk, findings=findings)


def reframe_solomon_illeism(text: str, observer_name: str = "Observer") -> SolomonMirrorResult:
    """Reframe 1st-person narrative into 3rd-person Illeism perspective (Solomon's Paradox)."""
    name = observer_name.strip() or "Observer"
    shifts = 0

    def _sub(pattern: str, repl: str, src: str) -> str:
        nonlocal shifts
        out, n = re.subn(pattern, repl, src, flags=re.IGNORECASE)
        shifts += n
        return out

    result = text
    result = _sub(r"\bI am\b", f"{name} is", result)
    result = _sub(r"\bI'm\b", f"{name} is", result)
    result = _sub(r"\bI have\b", f"{name} has", result)
    result = _sub(r"\bI've\b", f"{name} has", result)
    result = _sub(r"\bI\b", name, result)
    result = _sub(r"\bmy\b", f"{name}'s", result)
    result = _sub(r"\bmine\b", f"{name}'s", result)
    result = _sub(r"\bme\b", name, result)
    result = _sub(r"\bmyself\b", f"{name} themselves", result)

    return SolomonMirrorResult(
        observer_name=name,
        original_text=text,
        distanced_text=result,
        pronoun_shifts=shifts,
    )


def compile_popper_falsifier(claim: str) -> PopperFalsifierResult:
    """Compile a claim into a Popperian falsifiability assessment and refutation test."""
    cleaned = claim.strip()
    markers: list[str] = []
    for code, pat in _UNFALSIFIABLE_PATTERNS:
        if pat.search(cleaned):
            markers.append(code)

    has_observable = bool(_QUANTIFIABLE_RE.search(cleaned))
    score = 0.7 if has_observable else 0.35
    score -= 0.25 * len(markers)
    if len(cleaned) < 12:
        score -= 0.2
    score = max(0.0, min(1.0, round(score, 4)))
    falsifiable = score >= 0.5 and len(markers) == 0

    null_h = f"H0: The effect claimed in '{cleaned}' does not exceed baseline random variation."
    refutation = (
        f"Refuted if controlled measurement contradicts '{cleaned}' across >= 30 independent trials."
        if falsifiable
        else "Claim lacks a measurable observable or contains unfalsifiable hedging; add quantitative bounds."
    )
    return PopperFalsifierResult(
        claim=cleaned,
        falsifiable=falsifiable,
        falsifiability_score=score,
        null_hypothesis=null_h,
        refutation_condition=refutation,
        unfalsifiable_markers=markers,
    )

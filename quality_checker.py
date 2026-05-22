"""
quality_checker.py — Stage 5: Validate the final .de.srt and .en.srt output files.
"""

from __future__ import annotations

import sys
from pathlib import Path

from srt_utils import SrtSegment, parse_srt

# Known technical terms that should appear identically in both DE and EN subtitles.
TECH_TERMS = [
    "Docker", "Kubernetes", "Python", "JavaScript", "TypeScript",
    "API", "REST", "GraphQL", "HTTP", "HTTPS", "JSON", "YAML",
    "GitHub", "Git", "Linux", "Windows", "macOS",
    "Framework", "React", "Angular", "Vue", "Node.js",
    "CI/CD", "DevOps", "Cloud", "AWS", "Azure", "GCP",
    "PostgreSQL", "MySQL", "MongoDB", "Redis",
    "WebSocket", "gRPC", "OAuth", "JWT",
]

# Flag segment if EN/DE length ratio is outside this range.
MIN_RATIO = 0.4
MAX_RATIO = 2.5


def _check_segment_count(de: list[SrtSegment], en: list[SrtSegment]) -> bool:
    ok = len(de) == len(en)
    icon = "[OK]" if ok else "[FAIL]"
    print(f"  {icon} Segment count: {len(de)} DE / {len(en)} EN", end="")
    if ok:
        print(" (match)")
    else:
        print(" (MISMATCH — files may be misaligned)")
    return ok


def _check_no_empty(segments: list[SrtSegment], label: str) -> bool:
    empty = [s.index for s in segments if not s.text.strip()]
    ok = len(empty) == 0
    icon = "[OK]" if ok else "[WARN]"
    print(f"  {icon} No empty segments ({label})", end="")
    if empty:
        print(f" — empty at indices: {empty[:10]}")
    else:
        print()
    return ok


def _check_timestamps_sequential(segments: list[SrtSegment], label: str) -> bool:
    issues: list[int] = []
    for i in range(1, len(segments)):
        if segments[i].start < segments[i - 1].end - 0.001:
            issues.append(segments[i].index)
    ok = len(issues) == 0
    icon = "[OK]" if ok else "[WARN]"
    print(f"  {icon} Timestamps sequential ({label})", end="")
    if issues:
        print(f" — overlaps at indices: {issues[:10]}")
    else:
        print()
    return ok


def _check_tech_terms(
    de_segments: list[SrtSegment], en_segments: list[SrtSegment]
) -> bool:
    """Check that known tech terms present in DE are also present in EN."""
    de_text = " ".join(s.text for s in de_segments)
    en_text = " ".join(s.text for s in en_segments)
    missing: list[str] = []
    for term in TECH_TERMS:
        if term in de_text and term not in en_text:
            missing.append(term)
    ok = len(missing) == 0
    icon = "[OK]" if ok else "[WARN]"
    print(f"  {icon} Tech term preservation", end="")
    if missing:
        print(f" — missing in EN: {missing}")
    else:
        print()
    return ok


def _check_length_ratios(
    de_segments: list[SrtSegment], en_segments: list[SrtSegment]
) -> list[int]:
    """Return indices of segments where EN/DE length ratio is suspiciously off."""
    flagged: list[int] = []
    for de_seg, en_seg in zip(de_segments, en_segments):
        de_len = max(len(de_seg.text), 1)
        en_len = len(en_seg.text)
        ratio = en_len / de_len
        if ratio < MIN_RATIO or ratio > MAX_RATIO:
            flagged.append(de_seg.index)
    return flagged


def run_quality_check(de_srt_path: Path, en_srt_path: Path) -> bool:
    """
    Run all quality checks on the output SRT files.
    Prints a human-readable report. Returns True if all hard checks pass.
    """
    de_segments = parse_srt(de_srt_path)
    en_segments = parse_srt(en_srt_path)

    all_pass = True

    count_ok = _check_segment_count(de_segments, en_segments)
    all_pass = all_pass and count_ok

    _check_no_empty(de_segments, "DE")
    _check_no_empty(en_segments, "EN")
    _check_timestamps_sequential(de_segments, "DE")
    _check_timestamps_sequential(en_segments, "EN")
    _check_tech_terms(de_segments, en_segments)

    if count_ok:
        flagged = _check_length_ratios(de_segments, en_segments)
        if flagged:
            print(f"  [WARN] {len(flagged)} segment(s) flagged for review (unusual EN/DE length ratio):")
            for idx in flagged[:10]:
                de_seg = next(s for s in de_segments if s.index == idx)
                en_seg = next(s for s in en_segments if s.index == idx)
                print(f"       #{idx}  DE: {de_seg.text[:60]!r}")
                print(f"            EN: {en_seg.text[:60]!r}")
        else:
            print("  [OK] Length ratios look normal")
    else:
        print("  [SKIP] Skipping length ratio check (segment count mismatch)")

    return all_pass

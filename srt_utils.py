"""
srt_utils.py — Shared SRT parsing and writing utilities.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass
class SrtSegment:
    index: int
    start: float  # seconds
    end: float    # seconds
    text: str


# ── Timestamp helpers ──────────────────────────────────────────────────────────

def format_timestamp(seconds: float) -> str:
    """Convert float seconds → 'HH:MM:SS,mmm' SRT timestamp string."""
    assert seconds >= 0, f"Negative timestamp: {seconds}"
    millis = round(seconds * 1000)
    ms = millis % 1000
    s = (millis // 1000) % 60
    m = (millis // 60_000) % 60
    h = millis // 3_600_000
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def parse_timestamp(ts: str) -> float:
    """Convert 'HH:MM:SS,mmm' SRT timestamp string → float seconds."""
    ts = ts.strip().replace(".", ",")  # tolerate dot separator
    match = re.match(r"(\d+):(\d{2}):(\d{2}),(\d{3})", ts)
    if not match:
        raise ValueError(f"Invalid SRT timestamp: {ts!r}")
    h, m, s, ms = (int(g) for g in match.groups())
    return h * 3600 + m * 60 + s + ms / 1000


# ── SRT parser ─────────────────────────────────────────────────────────────────

_BLOCK_RE = re.compile(
    r"(\d+)\s*\n"
    r"(\d{1,2}:\d{2}:\d{2}[,\.]\d{3})\s*-->\s*(\d{1,2}:\d{2}:\d{2}[,\.]\d{3})\s*\n"
    r"([\s\S]*?)(?=\n\n|\Z)",
    re.MULTILINE,
)


def parse_srt(filepath: str | Path) -> list[SrtSegment]:
    """Parse an SRT file and return a list of SrtSegment objects."""
    text = Path(filepath).read_text(encoding="utf-8-sig")  # handle BOM
    segments: list[SrtSegment] = []
    for m in _BLOCK_RE.finditer(text):
        idx = int(m.group(1))
        start = parse_timestamp(m.group(2))
        end = parse_timestamp(m.group(3))
        content = m.group(4).strip()
        segments.append(SrtSegment(index=idx, start=start, end=end, text=content))
    return segments


# ── Styling helpers ────────────────────────────────────────────────────────────

def apply_styling(segments: list[SrtSegment], color: str | None) -> list[SrtSegment]:
    """
    Wrap each segment's text in <font color="..."> tags if a color is provided.
    Prevents double-wrapping if the tag is already present.
    """
    if not color:
        return segments

    for seg in segments:
        # Check if already wrapped (basic check for <font color=...>)
        if not re.search(r"<font color=.*?>", seg.text, re.IGNORECASE):
            seg.text = f'<font color="{color}">{seg.text}</font>'
    return segments


# ── SRT writer ─────────────────────────────────────────────────────────────────

def write_srt(segments: list[SrtSegment], filepath: str | Path) -> None:
    """Write a list of SrtSegment objects to an SRT file."""
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    lines: list[str] = []
    for seg in segments:
        lines.append(str(seg.index))
        lines.append(f"{format_timestamp(seg.start)} --> {format_timestamp(seg.end)}")
        lines.append(seg.text)
        lines.append("")  # blank line separator
    path.write_text("\n".join(lines), encoding="utf-8")

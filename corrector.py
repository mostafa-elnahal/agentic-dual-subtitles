"""
corrector.py — Stage 3: Agentic Correction of Technical Terms.

This module is designed for an 'Agent-First' workflow.
Instead of calling a cloud API, it provides instructions for an AI Agent
(like Antigravity or Cursor) to apply the 'Subtitle Specialist' skill.
"""

from __future__ import annotations

import sys
from pathlib import Path

from srt_utils import SrtSegment, parse_srt, write_srt


def correct(raw_srt_path: Path, output_path: Path) -> list[SrtSegment]:
    """
    Handoff point for AI-agent correction.
    If the output already exists, it assumes the agent has finished its work.
    """
    segments = parse_srt(raw_srt_path)
    
    if output_path.exists():
        print(f"      [AGENT] Corrected file found at {output_path}")
        return parse_srt(output_path)

    print("\n" + "!" * 60)
    print(" AGENTIC ACTION REQUIRED:")
    print(f" Please use your AI Agent to apply the 'Subtitle Specialist' skill")
    print(f" to the raw German transcription file:")
    print(f" {raw_srt_path.absolute()}")
    print("\n Once the agent writes the corrected file to:")
    print(f" {output_path.absolute()}")
    print(" ... run the tool again to finish the translation.")
    print("!" * 60 + "\n")
    
    sys.exit(0)  # Exit to wait for agent


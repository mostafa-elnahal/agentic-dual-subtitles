"""
translator.py — Stage 4: Agentic Translation.

This module is designed for an 'Agent-First' workflow.
Instead of calling a cloud API, it provides instructions for an AI Agent
to perform high-quality technical translation.
"""

from __future__ import annotations

import sys
from pathlib import Path

from srt_utils import SrtSegment, parse_srt, write_srt


def translate_srt(de_srt_path: Path, output_path: Path) -> list[SrtSegment]:
    """
    Handoff point for AI-agent translation.
    If the output already exists, it assumes the agent has finished its work.
    """
    if output_path.exists():
        print(f"      [AGENT] Translated file found at {output_path}")
        return parse_srt(output_path)

    print("\n" + "!" * 60)
    print(" AGENTIC ACTION REQUIRED:")
    print(f" Please use your AI Agent to translate the corrected German file")
    print(f" into idiomatic, technical English.")
    print(f" Source: {de_srt_path.absolute()}")
    print("\n Once the agent writes the translated file to:")
    print(f" {output_path.absolute()}")
    print(" ... run the tool again to finalize quality checks.")
    print("!" * 60 + "\n")
    
    sys.exit(0)  # Exit to wait for agent


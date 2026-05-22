"""
prep_generator.py — Stage 6: Agentic Preparation Material (A1 German Lesson).

This module is designed for an 'Agent-First' workflow.
It provides instructions for an AI Agent to generate a natural A1-level 
German mini-lesson based on the finalized bilingual subtitles.
"""

from __future__ import annotations

import sys
from pathlib import Path


def generate_prep(de_srt_path: Path, en_srt_path: Path, output_path: Path) -> None:
    """
    Handoff point for AI-agent prep material generation.
    If the output already exists, it assumes the agent has finished its work.
    """
    if output_path.exists():
        print(f"      [AGENT] Preparation material found at {output_path}")
        return

    print("\n" + "!" * 60)
    print(" AGENTIC ACTION REQUIRED:")
    print(f" Please use your AI Agent to generate a standalone A1-level")
    print(f" German mini-lesson from the finalized subtitles.")
    print(f" Source DE: {de_srt_path.absolute()}")
    print(f" Source EN: {en_srt_path.absolute()}")
    print("\n Use the 'Prep Lesson Specialist' skill to ensure the output")
    print(" is a genuine, standalone lesson useful for independent study.")
    print("\n Once the agent writes the lesson to:")
    print(f" {output_path.absolute()}")
    print(" ... run the tool again to finalize.")
    print("!" * 60 + "\n")
    
    sys.exit(0)  # Exit to wait for agent

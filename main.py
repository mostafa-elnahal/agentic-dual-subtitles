"""
main.py — CLI entry point for the YouTube Dual Subtitles pipeline.

This tool follows an 'Agent-First' philosophy:
1. Hardware Stage: Stage 1 (Download) & Stage 2 (Transcribe) run locally.
2. Intelligence Stage: Stage 3 (Correction) & Stage 4 (Translation) are handled by your AI Agent.
3. Validation Stage: Stage 5 (Quality Check) validates the agent's work.

Usage:
    # Run Part 1 (Hardware):
    python main.py <youtube_url> --stop-after-stage 2
    
    # Run Part 2 (Validation) - after the agent has processed the files:
    python main.py <youtube_url>
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from dotenv import load_dotenv

# Load .env file if present (before any other imports that read os.environ)
load_dotenv()

from downloader import download_video
from transcriber import transcribe
from corrector import correct
from translator import translate_srt
from quality_checker import run_quality_check
from srt_utils import SrtSegment, parse_srt, write_srt, apply_styling


OUTPUT_DIR = Path("output")


def _stage_banner(n: int, total: int, description: str) -> None:
    print(f"\n[{n}/{total}] {description}...")


def build_paths(title: str) -> dict[str, Path]:
    """Return all expected file paths for a given video title."""
    video_dir = OUTPUT_DIR / title
    subtitles_dir = video_dir / "subtitles"
    return {
        "video":   video_dir / f"{title}.mp4",
        "raw_de":  subtitles_dir / f"{title}.raw.de.srt",
        "de":      subtitles_dir / f"{title}.de.srt",
        "en":      subtitles_dir / f"{title}.en.srt",
        "prep":    video_dir / "prep.md",
        "stats":   video_dir / "statistics.json",
    }


def main() -> None:
    # Ensure stdout/stderr handle UTF-8, especially for special chars in video titles
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    if hasattr(sys.stderr, 'reconfigure'):
        sys.stderr.reconfigure(encoding='utf-8')

    parser = argparse.ArgumentParser(
        description="Generate dual German + English SRT subtitles from a YouTube video.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py "https://www.youtube.com/watch?v=XXXXXXX"
  python main.py "https://www.youtube.com/watch?v=XXXXXXX" --force
        """,
    )
    parser.add_argument("url", help="YouTube video URL")
    parser.add_argument(
        "--force",
        action="store_true",
        help="Re-run all stages even if output files already exist (disables checkpointing)",
    )
    parser.add_argument(
        "--stop-after-stage",
        type=int,
        default=None,
        help="Stop execution after a specific stage (1-5)",
    )
    args = parser.parse_args()

    url: str = args.url
    force: bool = args.force
    stop_after: int | None = args.stop_after_stage
    total_stages = 6

    overall_start = time.perf_counter()
    process_stats: dict = {
        "url": url,
        "stages": {},
    }

    print("=" * 60)
    print(" YouTube Dual Subtitles")
    print("=" * 60)

    # Load configuration for styling
    from downloader import CONFIG_FILE
    config = {}
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            config = json.load(f)
    styles = config.get("translation_style", {})

    # ── Stage 1: Download ──────────────────────────────────────────────────────
    _stage_banner(1, total_stages, "Downloading video")
    s1_start = time.perf_counter()

    video_path, title, metadata = download_video(url)
    paths = build_paths(title)
    
    s1_duration = time.perf_counter() - s1_start
    process_stats["video_metadata"] = metadata
    process_stats["stages"]["1_download"] = {"duration_sec": round(s1_duration, 2)}
    
    print(f"      Saved: {video_path}")
    print(f"      Size: {metadata.get('filesize_bytes', 0) / (1024*1024):.2f} MB")

    if stop_after == 1:
        print("\n[STOP] Pipeline stopped after Stage 1 as requested.")
        return

    # ── Stage 2: Transcribe ────────────────────────────────────────────────────
    _stage_banner(2, total_stages, "Transcribing German (this may take 20–40 min)")
    s2_start = time.perf_counter()

    if not force and paths["raw_de"].exists():
        print(f"      SKIP: Checkpoint found, skipping: {paths['raw_de']}")
        from srt_utils import parse_srt
        raw_segments = parse_srt(paths["raw_de"])
        s2_duration = 0
    else:
        raw_segments = transcribe(video_path, paths["raw_de"])
        s2_duration = time.perf_counter() - s2_start

    process_stats["stages"]["2_transcription"] = {
        "duration_sec": round(s2_duration, 2),
        "segments_count": len(raw_segments),
    }

    print(f"      Saved: {paths['raw_de']} ({len(raw_segments)} segments)")

    # Save stats after hardware stages
    process_stats["total_hardware_duration_sec"] = round(time.perf_counter() - overall_start, 2)
    with open(paths["stats"], "w", encoding="utf-8") as f:
        json.dump(process_stats, f, indent=4)
        print(f"      Statistics saved to: {paths['stats']}")

    if stop_after == 2:
        print("\n[STOP] Pipeline stopped after Stage 2 as requested.")
        return

    # ── Stage 3: Agentic Correction ──────────────────────────────────────────────
    _stage_banner(3, total_stages, "Agentic Correction (Handoff to AI Agent)")


    if not force and paths["de"].exists():
        print(f"      SKIP: Checkpoint found, skipping: {paths['de']}")
        from srt_utils import parse_srt
        de_segments = parse_srt(paths["de"])
    else:
        de_segments = correct(paths["raw_de"], paths["de"])

    de_segments = apply_styling(de_segments, styles.get("de", {}).get("color"))
    write_srt(de_segments, paths["de"])
    print(f"      Saved: {paths['de']} (Styled)")

    if stop_after == 3:
        print("\n[STOP] Pipeline stopped after Stage 3 as requested.")
        return

    # ── Stage 4: Agentic Translation ─────────────────────────────────────────────
    _stage_banner(4, total_stages, "Agentic Translation (Handoff to AI Agent)")


    if not force and paths["en"].exists():
        print(f"      SKIP: Checkpoint found, skipping: {paths['en']}")
    else:
        translate_srt(paths["de"], paths["en"])

    en_segments = parse_srt(paths["en"])
    en_segments = apply_styling(en_segments, styles.get("en", {}).get("color"))
    write_srt(en_segments, paths["en"])
    print(f"      Saved: {paths['en']} (Styled)")

    if stop_after == 4:
        print("\n[STOP] Pipeline stopped after Stage 4 as requested.")
        return

    # ── Stage 5: Quality Check ─────────────────────────────────────────────────
    _stage_banner(5, total_stages, "Quality check")

    all_pass = run_quality_check(paths["de"], paths["en"])

    if stop_after == 5:
        print("\n[STOP] Pipeline stopped after Stage 5 as requested.")
        return

    # ── Stage 6: Preparation Material ──────────────────────────────────────────
    _stage_banner(6, total_stages, "Preparation Material (Handoff to AI Agent)")

    from prep_generator import generate_prep
    generate_prep(paths["de"], paths["en"], paths["prep"])

    # ── Done ───────────────────────────────────────────────────────────────────
    print()
    print("=" * 60)
    if all_pass:
        print(" OK: Done! Files saved to output/")
    else:
        print(" WARN: Done with warnings. Review flagged segments above.")
    print(f"    DE subtitles: {paths['de']}")
    print(f"    EN subtitles: {paths['en']}")
    print(f"    Prep Lesson:  {paths['prep']}")
    print("=" * 60)



if __name__ == "__main__":
    main()

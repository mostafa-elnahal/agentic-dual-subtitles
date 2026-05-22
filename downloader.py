"""
downloader.py — Stage 1: Download audio from a YouTube URL using yt-dlp.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yt_dlp


OUTPUT_DIR = Path("output")
CONFIG_FILE = Path("config.json")


def _load_config() -> dict:
    """Load configuration from config.json."""
    if CONFIG_FILE.exists():
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as exc:
            print(f"WARNING: Could not load config.json: {exc}")
    return {}


def _sanitize_title(title: str) -> str:
    """Remove characters that are unsafe in filenames."""
    sanitized = re.sub(r'[\\/*?:"<>|]', "_", title)
    sanitized = sanitized.strip(". ")
    return sanitized or "video"


def download_video(url: str) -> tuple[Path, str, dict]:
    """
    Download video from a YouTube URL based on quality preferences.

    Returns:
        (video_path, sanitized_title, metadata)

    Raises:
        SystemExit on download failure.
    """
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    config = _load_config()
    quality_pref = config.get("video_quality", "720")

    video_title: str = "video"
    metadata: dict = {
        "quality_preference": quality_pref,
    }

    ydl_opts: dict = {
        # Select best video with height <= preference, and best audio
        "format": f"bestvideo[height<={quality_pref}]+bestaudio/best[height<={quality_pref}]",
        "merge_output_format": "mp4",
        "outtmpl": str(OUTPUT_DIR / "%(title)s" / "%(title)s.%(ext)s"),
        "quiet": True,
        "no_warnings": True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            if info is None:
                print("ERROR: Could not extract video info.", file=sys.stderr)
                sys.exit(1)

            # Handle playlist wrapper
            if "entries" in info:
                info = info["entries"][0]

            video_title = _sanitize_title(info.get("title", "video"))
            
            # Get the actual filename yt-dlp decided on
            final_path = Path(ydl.prepare_filename(info))
            
            # Extract metadata
            metadata.update({
                "video_id": info.get("id"),
                "duration_sec": info.get("duration"),
                "width": info.get("width"),
                "height": info.get("height"),
                "filesize_bytes": info.get("filesize") or info.get("filesize_approx"),
                "fps": info.get("fps"),
            })

    except yt_dlp.utils.DownloadError as exc:
        print(f"ERROR: Download failed: {exc}", file=sys.stderr)
        sys.exit(1)

    # yt-dlp merges to mp4 as requested
    video_path = final_path.with_suffix(".mp4")
    
    # The title should match the directory name for main.py's path building
    # Since outtmpl is "%(title)s/%(title)s.%(ext)s", the parent dir name is what we want
    effective_title = video_path.parent.name

    # Best-effort search if exact path doesn't exist (e.g. merge failure or extension mismatch)
    if not video_path.exists():
        video_dir = video_path.parent
        video_files = list(video_dir.glob("*.mp4"))
        if len(video_files) == 1:
            video_path = video_files[0]
        elif video_files:
            # Pick the most recently modified
            video_path = max(video_files, key=lambda p: p.stat().st_mtime)
        else:
            print(f"ERROR: Could not find downloaded video file in {video_dir}", file=sys.stderr)
            sys.exit(1)

    return video_path, effective_title, metadata

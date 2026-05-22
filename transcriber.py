"""
transcriber.py — Stage 2: Transcribe audio using faster-whisper (German model).

Model: primeline/whisper-large-v3-turbo-german
  - Fine-tuned for German speech, 2.6% WER
  - ~1.62 GB download, cached in ./models/ (not C: drive)
  - Runs on CPU with int8 quantization
"""

from __future__ import annotations

import sys
from pathlib import Path

from faster_whisper import WhisperModel

from srt_utils import SrtSegment, write_srt

MODEL_ID = "TheChola/whisper-large-v3-turbo-german-faster-whisper"
MODELS_DIR = Path("models")


def transcribe(audio_path: Path, output_path: Path) -> list[SrtSegment]:
    """
    Transcribe German audio to SRT using a CPU-quantized Whisper model.

    - Downloads the model to ./models/ on first run (~1.62 GB).
    - Subsequent runs use the cached model.

    Returns the list of SrtSegment objects.
    """
    MODELS_DIR.mkdir(parents=True, exist_ok=True)

    print(f"      Model: {MODEL_ID} (CPU, int8)")
    print(f"      Model cache: {MODELS_DIR.resolve()}")
    print("      Loading model (downloading on first run, ~1.62 GB)...")

    try:
        model = WhisperModel(
            MODEL_ID,
            device="cpu",
            compute_type="int8",
            download_root=str(MODELS_DIR),
        )
    except Exception as exc:
        print(f"ERROR: Failed to load Whisper model: {exc}", file=sys.stderr)
        sys.exit(1)

    print(f"      Transcribing '{audio_path.name}'...")
    print("      (This can take 20–40 min for a 10-min video on CPU — please be patient)")

    try:
        segments_iter, info = model.transcribe(
            str(audio_path),
            language="de",
            beam_size=5,
            vad_filter=True,       # Filter silence → fewer hallucinations
            word_timestamps=False, # Segment-level timestamps are enough for SRT
        )
    except Exception as exc:
        print(f"ERROR: Transcription failed: {exc}", file=sys.stderr)
        sys.exit(1)

    # Consume the generator; log progress every 10 segments
    srt_segments: list[SrtSegment] = []
    for raw_seg in segments_iter:
        idx = len(srt_segments) + 1
        srt_segments.append(
            SrtSegment(
                index=idx,
                start=raw_seg.start,
                end=raw_seg.end,
                text=raw_seg.text.strip(),
            )
        )
        if idx % 10 == 0:
            print(f"      ... {idx} segments transcribed", end="\r")

    print()  # newline after \r progress

    if not srt_segments:
        print("WARNING: Transcription produced zero segments. Check the audio file.", file=sys.stderr)

    write_srt(srt_segments, output_path)
    return srt_segments

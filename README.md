# YouTube Dual Subtitles for german learners 

I built this AI workflow to help English speaking german learners like me download and watch online videos with both german and english subtitles.. it also generates a lesson to prepare you to watch the video

## Features

- **6-Stage Pipeline:** Download → Transcribe → [Agent] Correct → [Agent] Translate → Quality Check → [Agent] Prep Lesson.
- **Video Input:** enter the video url to download.
- **Configurable:** Easily change download resolution and define subtitle colors (`translation_style`) in `config.json`.
- **Accurate transcription:** Uses `faster-whisper` with `int8` quantization.
- **Agent Intelligence:** Hands off correction, translation, and lesson prep to your integrated AI Agent.
- **Organized Output:** SRT files are in `subtitles/`, and the German lesson is saved as `prep.md`.
- **Checkpointing:** Automatically skips already-completed stages.
- **Antigravity Integration:** Native `/translate-video` workflow.

## 🛠 Setup

### 1. agent setup:

    just give this to your code agent and it will setup the workflow and tell you how to use it

### 2. Environment

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configuration (`.env` & `config.json`)

1. **API Tokens:** Create a `.env` file based on `.env.example`:

   - `HF_TOKEN`: Your Hugging Face "Read" token (for the German model).
2. **Preferences:** Update `config.json` to change default behaviors:

   - `video_quality`: Set desired vertical resolution (e.g., `"1080"`, `"720"`, `"480"`). Defaults to `"720"`.
   - `translation_style`: Set HTML color codes for specific languages (e.g., green for `en`).

### 3. Authentication

- **Hugging Face:** Set `HF_TOKEN` in `.env`.
- **Integrated AI Agent:** No cloud authentication needed. The tool is designed to work with **Antigravity**, **Cursor**, **Claude Code**, and other agentic environments.

## 🚀 Agentic Workflow

This workspace is built to be "Agent-First." Instead of using fragile cloud APIs, it leverages the intelligence already present in your AI-integrated editor.

1. **Hardware Stage:** Run the transcription pipeline to generate raw German text.

   ```powershell
   .venv\Scripts\python main.py "[URL]" --stop-after-stage 2
   ```
2. **Intelligence Stage:** Ask your AI Agent to apply the **Subtitle Specialist** skill:
   *"Antigravity, apply the Subtitle Specialist skill to fix and translate the raw SRT."*
3. **Validation Stage:** Run the script again to finalize and run quality checks:

   ```powershell
   .venv\Scripts\python main.py "[URL]"
   ```

## 📁 Project Structure

- `main.py`: CLI entry point and pipeline orchestrator.
- `downloader.py`: Stage 1 - yt-dlp audio extraction.
- `transcriber.py`: Stage 2 - Faster Whisper transcription.
- `corrector.py`: Stage 3 - Agentic technical correction.
- `translator.py`: Stage 4 - Agentic translation (DE -> EN).
- `quality_checker.py`: Stage 5 - Final validation and reporting.
- `prep_generator.py`: Stage 6 - Agentic German mini-lesson generation.
- `srt_utils.py`: Shared utilities for SRT parsing, writing, and styling.
- `output/`: Directory where all generated subtitles and videos are saved.
  - `<video_title>/subtitles/`: Contains all `.srt` files for that specific video.
- `.agents/`: Antigravity workflow and skill definitions.

# Project Conventions for AI Agents

These rules ensure consistency and reliability across all automated and agentic stages of the YouTube Dual Subtitles pipeline.

## 1. Output Structure
- All video-specific outputs MUST be contained in `output/<sanitized_title>/`.
- All subtitle files (.srt) MUST be stored in the `subtitles/` subfolder: `output/<sanitized_title>/subtitles/`.
- The German lesson (`prep.md`) MUST be stored in the video directory: `output/<sanitized_title>/prep.md`.
- The main directory should only contain the video file, `prep.md`, and `statistics.json`.

## 2. Configuration & Styling
- Always check `config.json` for general settings.
- Respect the `translation_style` configuration.
- Styling (font tags) is automatically applied by the system after `corrector.py` and `translator.py` return. However, agents SHOULD check if styling is already present to avoid double-wrapping.

## 3. Agent-First Handoffs
- This project uses a "stop-and-ask" pattern for intelligence-heavy tasks.
- **Stage 3 (Correction)** and **Stage 4 (Translation)** are designed to exit and wait for an AI Agent.
- When an agent completes these files, they should be written directly to the target path:
  - Correction -> `output/.../subtitles/<title>.de.srt`
  - Translation -> `output/.../subtitles/<title>.en.srt`

## 4. Technical Accuracy
- Use the **Subtitle Specialist** skill (`.agents/skills/subtitle-specialist/SKILL.md`) for all German corrections and English translations.
- Use the **Prep Lesson Specialist** skill (`.agents/skills/prep-lesson-specialist/SKILL.md`) for generating the A1 German mini-lesson.
- Prioritize preserving specific technical terms (e.g., .NET, C#, LINQ, Docker).

## 5. Environment
- Use `.venv` for all Python executions.
- Ensure `HF_TOKEN` is present in `.env` before running Stage 2 (Transcription).

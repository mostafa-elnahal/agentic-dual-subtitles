---
description: generate dual German + English subtitles for a YouTube video
---

This workflow automates the 6-stage pipeline to download, transcribe, correct, translate, verify subtitles, and generate preparation material.

### Prerequisites
- Hugging Face token in `.env` for the fine-tuned model.

### Steps
1. Ensure the virtual environment is ready.
// turbo
2. Run the translation pipeline:
   `.venv\Scripts\python main.py "[YOUTUBE_URL]"`

3. Review the finalized `.srt` files and quality report in the `output/` directory.

---
*Note: Transcription can take some minutes on CPU for standard videos.*
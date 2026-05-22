# Subtitle Specialist Skill

This skill provides expertise in correcting and translating technical German-to-English subtitles, specifically tailored for programming and IT content.

## Domain Expertise
- **Correcting German Transcriptions:** Identifying common Whisper transcription errors for technical terms (e.g., "Link" -> "LINQ", "Doker" -> "Docker").
- **Technical Translation:** Translating complex software engineering concepts from German to idiomatic English.
- **SRT Management:** Maintaining exact time-sync and segment indexing consistency.

## File Conventions

| File | Purpose |
| :--- | :--- |
| `output/<title>/subtitles/<title>.raw.de.srt` | **Input** — Raw Whisper transcription (German) |
| `output/<title>/subtitles/<title>.de.srt` | **Output** — Corrected German subtitles |
| `output/<title>/subtitles/<title>.en.srt` | **Output** — Translated English subtitles |

### SRT Format Reference
```
1
00:00:01,000 --> 00:00:04,500
Dies ist der erste Untertitel.

2
00:00:05,000 --> 00:00:08,200
Dies ist der zweite Untertitel.
```
Each segment has: **index**, **timestamp line** (`HH:MM:SS,mmm --> HH:MM:SS,mmm`), **text**, and a **blank line** separator.

## Usage Instructions

### Phase 1: Correction (German → German)
Read the `raw.de.srt` file and produce the corrected `.de.srt`:
- Fix misspelled English technical terms embedded in German speech.
- Preserve the German structure, tone, and all timestamps.
- Do NOT translate in this step.
- The output segment count MUST match the input exactly.

### Phase 2: Translation (German → English)
Read the corrected `.de.srt` and produce the `.en.srt`:
- Translate to natural, idiomatic English.
- Use industry-standard terminology for code concepts.
- Preserve all SRT headers (index and timestamps) exactly as-is.

### Batch Guidance
- For videos with **≤80 segments**: process in a single pass.
- For videos with **>80 segments**: process in batches of ~50 segments to stay within context limits. Maintain segment numbering across batches.

## Common Technical Fixes
These are examples; apply your knowledge broadly to all technical domains.

| Raw Transcription | Corrected Term |
| :--- | :--- |
| Link / Linq | LINQ |
| C-Sharp | C# |
| Dot Net / Dotnet | .NET |
| Freimwork | Framework |
| Klauster | Cluster |
| Doker | Docker |
| Kubernetis | Kubernetes |
| Rest Api | REST API |
| Githab | GitHub |
| Endpunkt | Endpoint |
| Deployen | deployen *(keep as-is, valid Denglisch verb)* |

## Verification Checklist
- [ ] Segment count matches the original raw file.
- [ ] Timestamps are completely unmodified.
- [ ] Technical terms are capitalized correctly (e.g., LINQ, .NET, Docker).
- [ ] Idiomatic English phrasing is used in the translation.
- [ ] No German text remains in the `.en.srt` file.

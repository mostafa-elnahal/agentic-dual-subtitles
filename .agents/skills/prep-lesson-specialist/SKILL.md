# Prep Lesson Specialist Skill

This skill focuses on generating high-quality, standalone A1-level German lessons derived from technical or general video transcripts. The goal is to create a learning resource that prepares the viewer for the video while remaining valuable as independent study material.

## Core Objective
Create a **natural German lesson** that teaches real language concepts found in the source material. The output should be **primarily in German** and read like a clean, professional textbook chapter.

## File Conventions

| File | Purpose |
| :--- | :--- |
| `output/<title>/subtitles/<title>.de.srt` | **Input** — Finalized German subtitles |
| `output/<title>/subtitles/<title>.en.srt` | **Input** — Finalized English subtitles |
| `output/<title>/prep.md` | **Output** — German Preparation Lesson |

## Lesson Structure (`prep.md`)

### 1. Title (Titel)
The title MUST be in German: **# Deutsche Vorbereitungslektion: [Subject]**

### 2. Distributed Instructions (Verteilte Anleitungen)
Do NOT include a block of instructions at the top. Instead, place exactly **one practical, actionable study tip** (in German, using `> blockquote` formatting) at the beginning of EVERY major section.

### 3. 🧱 Wortschatz (Vocabulary)
> **Tipp (Beispiel):** Lies jede Zeile laut vor und achte auf den Artikel (der/die/das).

Organize words into **sub-categories** (Substantive, Verben, Adjektive/Adverbien).
- **Aim for 20–30 words** for a typical video.
- Include gender and plural for nouns.
- Include a simple, original example sentence for each word.
- Provide a clear English translation for the word (the example sentence stays in German).

### 4. 📐 Grammatik-Fokus (Grammar Spotlight)
> **Tipp (Beispiel):** Du musst diese Regeln noch nicht selbst anwenden — erkenne sie einfach, wenn du sie hörst.

Identify **2–3 grammar concepts** (e.g., separable verbs, modal verbs, word order with weil/dass).
- Explain each concept simply for an A1 learner.
- Use tables for patterns and provided multiple examples.

### 5. 🗣️ Alltagsdeutsch (Everyday Expressions)
> **Tipp (Beispiel):** Diese Ausdrücke wirst du ständig hören — nicht nur in diesem Video, sondern überall.

Extract **8–12 common conversational phrases**. focus on phrases useful in daily life.

### 6. 💡 Tipps & Tricks (Language & Culture Tips)
> **Tipp (Beispiel):** Achte beim Schauen besonders auf diese Muster — du wirst sie sofort erkennen!

Provide practical insights: Filler words (also, mal), Denglisch, and Compound Nouns.

## Quality Standards
- **German-First**: Headers and instructions must be in German (English in brackets is allowed for headers).
- **Distributed Tips**: One blockquote tip per section.
- **Thorough coverage**: Aim for 25+ vocabulary words for longer videos.
- **No content summaries**: Focus purely on the *language*.
- **A1 complexity**: Keep German explanations simple and beginner-friendly.

## Verification Checklist
- [ ] Title is `# Deutsche Vorbereitungslektion: ...`
- [ ] Headers are primarily in German.
- [ ] Exactly one blockquote tip per section.
- [ ] Vocabulary has 20+ words organized by category.
- [ ] No timestamps or chronological video outlines.
- [ ] The material feels like a professional, standalone German lesson.

# Multilingual Media & Language QA Portfolio

A structured quality-assessment (QA) portfolio demonstrating **multilingual video/audio evaluation**, **speech & singing naturalness review**, **code-switching & language identification**, and **transcript quality auditing** across **Vietnamese** and **English**.

> **Live Interactive Viewer:** Open [`index.html`](./index.html) (or view via GitHub Pages if enabled) to filter evaluation logs, inspect timestamped issue annotations, and compare Before/After transcript corrections.

---

## Scope & Core Competencies

| Dimension | What Is Evaluated |
| :--- | :--- |
| **Speech & Singing Naturalness** | Native prosody, colloquial phrasing, tonal preservation in Vietnamese singing, and distinguishing authentic delivery from stiff, scripted, or machine-translated speech |
| **Grammar & Lexical Accuracy** | Vietnamese diacritics, regional/register appropriateness, English syntax, and lyric word-choice coherence |
| **Language ID & Code-Switching** | Target-language compliance, flagging unintended English–Vietnamese code-switching, unadapted loanwords, and unintelligible segments |
| **Audio / Video Quality** | Background noise, overlapping speakers, mic clipping, A/V lip-sync drift, and off-topic visual distractions |
| **Transcript QA Auditing** | ASR vs. human transcript verification, speaker diarization (`[S1]`/`[S2]`), punctuation, and verbatim vs. clean-read normalization |

---

## Repository Structure

```text
multilingual-media-qa/
├── README.md                              # Project overview & QA workflow
├── index.html                             # Interactive static QA portfolio viewer
├── rubric/
│   └── evaluation-rubric.md               # 1–5 scoring scales & issue severity taxonomy
├── samples/
│   ├── 01-video-evaluation-log.csv        # Machine-readable timestamped QA log (20+ findings)
│   ├── 01-video-evaluation-report.md      # Human-readable review summaries (Conversations & Singing)
│   ├── 02-transcript-qa-corrections.md    # Before/After transcript diffs & linguistic rationale
│   └── 02-transcript-qa-diff.json         # Structured JSON of transcript error patterns
└── scripts/
    └── validate_qa_logs.py                # Zero-dependency schema, timestamp & score validator
```

---

## Sample Coverage Summary

| Sample ID | Language | Format | Key QA Focus | Overall Score |
| :--- | :--- | :--- | :--- | :---: |
| `VN-CONV-01` | Vietnamese | Conversation (Podcast) | Native prosody vs. stiff scripted ad-read, fan hum | `4.2 / 5.0` |
| `VN-CS-02` | Vietnamese / English | Conversation (Vlog) | Code-switching flags, overlapping speech, off-topic B-roll | `3.1 / 5.0` |
| `VN-SING-03` | Vietnamese | Singing (Acoustic Ballad) | Tonal contour vs. melody, breath pops, phrasing | `4.4 / 5.0` |
| `EN-CONV-04` | English (L2) | Conversation (Interview) | Translated-sounding calques, A/V sync drift | `2.8 / 5.0` |
| `EN-SING-05` | English | Singing (Pop/Indie) | Slurred diction, backing-track masking, lyric mismatch | `3.3 / 5.0` |

---

## Annotation Standard (What / Where / Why)

Every logged issue follows a three-part diagnostic structure to ensure actionable feedback for model training and data curation:
1. **What:** Exact linguistic, acoustic, or visual defect category (e.g., `Code-Switching`, `Unnatural Calque`, `Tonal Distortion`, `Overlapping Speech`).
2. **Where:** Exact `MM:SS`–`MM:SS` timestamp range and speaker/channel reference.
3. **Why It Matters:** Impact on downstream ASR, TTS, or multimodal LLM training (e.g., degrades target-language purity, introduces unnatural prosody priors).

---

## Validation

Run the included Python validator to verify CSV/JSON schema integrity, timestamp ordering, and score bounds:

```bash
python scripts/validate_qa_logs.py
```
